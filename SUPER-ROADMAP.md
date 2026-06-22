# Super XsNeural-memory — Breakthrough Roadmap

> Goal: evolve XsNeural-memory from "persistent memory for agents" into a
> **real-time, semantic, self-optimizing** memory engine that is measurably
> faster and more accurate than the upstream baseline and than RAG/mem0-style
> competitors.

This roadmap is grounded in measured data, not speculation. The key finding
driving it: a focused benchmark (`benchmarks/bench_activation.py`) showed
spreading-activation recall is **I/O-bound** (~4.7 activations/s on a 3k-node
graph, dominated by sequential `get_neighbors` round-trips) — so the single
biggest lever is keeping the hot graph in memory.

## North-star metrics (definition of "super")

| Metric | Baseline | Target |
|---|---|---|
| Recall latency (p95) | ~270 ms | **< 20 ms** (10×+) |
| Recall throughput | ~4.7 /s | **100–500 /s** (20–100×) |
| Recall quality (precision@5) | keyword-only (BM25) | **+20%** via semantic fusion |
| Self-improvement | static params | eval score rises with use, **CI-gated** |
| Semantic recall (free tier) | ❌ Pro-only | ✅ **zero-config** |

## Pillars

### ① In-memory graph recall *(flagship performance)*
Cache the neuron/synapse graph in RAM (bounded LRU per brain, write-through,
generation-counter invalidation — mechanisms the engine already uses) so
spreading activation traverses memory instead of issuing a SQLite query per
hop. Measured before/after with `bench_activation.py`.
Risk: memory footprint at scale, cache consistency. Effort: M–L.

### ② Semantic / hybrid recall for the free tier
Optional local embeddings (`sentence-transformers` is already an extra) + a
light ANN, fused with BM25 via the engine's existing RRF
(`retrieval_fusion` / `score_fusion`). Zero-config with a small multilingual
model and graceful fallback. Risk: dependency weight, startup time. Effort: M.

### ③ Continuous recall-quality eval *(measurement backbone — do first)*
Turn `benchmarks/ground_truth.py` + `benchmarks/metrics.py` into a repeatable
harness producing precision/recall/MRR/NDCG@k + latency, capture a baseline,
add a Vietnamese ground-truth set, and gate regressions in CI. This de-risks
and proves every other pillar. Risk: low. Effort: S–M.

### ④ Vietnamese-first multilingual
Build on the NFC tokenizer fix: auto-route Vietnamese content through proper
word segmentation in the default path, a Vietnamese eval set, and
language-aware consolidation/dedup. Risk: low–M. Effort: M.

### ⑤ Online / self-tuning memory *(differentiator)*
The engine already has `consolidation`, `evolution`, `dream`,
`hippocampal_replay`, `drift_detection`. Make consolidation incremental/online
and add a guarded self-tuning loop that uses the eval harness to auto-adjust
activation thresholds / decay / weights per brain, with rollback on
regression. Risk: M–H (gated by eval). Effort: L.

### ⑥ Ship: distribution & polish
Push to GitHub (Ngocrongvat), green CI badge, publish to PyPI as
`xsneural-memory`, polish the dashboard and docs site. Effort: S–M.

## Phased delivery (dependency-ordered)

- **Phase 0 — Foundation:** ③ eval harness + baseline.
- **Phase 1 — Flagship:** ① in-memory graph (measured by `bench_activation.py`).
- **Phase 2 — Quality leap:** ② semantic + ④ Vietnamese (both gated by Phase 0).
- **Phase 3 — Differentiation:** ⑤ self-tuning.
- **Phase 4 — Ship:** ⑥ distribution.

Every pillar lands behind the Phase 0 eval gate and the full test suite,
so "super" is provable, not asserted.

## Progress & findings

- **Phase 0 — DONE.** `benchmarks/eval_recall.py` + `eval_baseline.json`.
  Baseline (lexical+graph, 25 queries): precision@5 0.248, recall@5 0.517,
  MRR 0.740, NDCG@5 0.519.
- **Phase 1 — DONE.** Opt-in in-memory neighbor cache (`graph_cache_enabled`),
  invalidated by a storage `graph_epoch`. Measured ~2.8x faster recall
  (150→53 ms median) with identical results; full suite stays green
  (7407 passed). Default off.
- **Phase 2 — IN PROGRESS (honest negative result).** The free-tier semantic
  path is already fully wired (encoder `EmbeddingStep` stores embeddings; recall
  does HNSW-or-brute-force semantic search fused via RRF) and was only dormant
  because `sentence-transformers` was not installed. Once installed:
  - Naively enabling semantic **regressed** the eval (P 0.248→0.208, MRR
    0.740→0.620): the small model injects loosely-related RRF candidates that
    dilute the already-strong lexical+graph ranking.
  - A fusion-weight sweep (`benchmarks/sweep_fusion.py`) could not find a
    *robust* win: run-to-run variance — driven by hash-seed-dependent
    tie-breaking in the recall path — **exceeds** the gap between fusion
    configs, so the "best" config flips between runs.
  - **Conclusion:** do not change production defaults on a noise-level signal.

- **Phase 2.5 — Recall determinism (DONE).** Root-caused the eval variance.
  It was **not** hash-seed/set ordering as first assumed: with the same
  `PYTHONHASHSEED` the eval still varied 14/25. The real cause is **random
  `uuid4` ids** — each fresh encode assigns new ids, and ranking *ties* at
  truncation caps resolved by id order. Fixes:
  - `engine/retrieval.py`: added deterministic id tiebreakers to the two
    ranking caps (top-activated neurons `[:20]`, scored fibers). For a
    *persisted* brain this makes recall reproducible across process restarts
    (ties resolve by the stable stored id, not container order).
  - `benchmarks/eval_recall.py`: seeds entity ids during eval so the harness
    is bit-reproducible (run-to-run identical), making it a reliable gate.
  - **Re-measured on the now-deterministic eval:** every fusion config
    (semantic OFF and all ON variants) yields *identical* metrics
    (P 0.176, R 0.391, MRR 0.640, NDCG 0.419) — semantic pays query-embedding
    latency (~7→30 ms) but changes **zero** retrieved results here. The true
    deterministic baseline (0.176) is lower than the earlier noisy 0.248.
- **Phase 2.6 — Semantic recall fixed & it works (DONE).** The "identical across
  fusion weights" result led to two real bugs, now fixed:
  1. `engine/steps/embedding_step.py` **never persisted the vector**. Its
     docstring claimed it wrote `_embedding` to neuron metadata, but the code
     only called `storage.vector_index_add()` — absent on InMemory/plain SQLite
     — so the recall brute-force scan found nothing. Fixed: it now also writes
     `_embedding` via `update_neuron` (confirmed: stored count 0 → 1).
  2. `embedding_similarity_threshold` default `0.7` was too high for
     all-MiniLM-L6-v2 (paraphrase pairs score ~0.35-0.6), so even with vectors
     stored, every match was filtered out. Lowered the default to `0.35`.
  - **Measured on the deterministic eval** (sweeping the threshold): semantic
    now lifts every metric monotonically — at 0.35: precision@5 0.176→0.240,
    recall@5 0.391→0.500, MRR 0.640→0.740, NDCG@5 0.419→**0.538** (+28%); at
    0.30, NDCG 0.575. Paraphrase queries with **zero keyword overlap** (e.g.
    "Which relational store backs our data layer?" → the PostgreSQL memory) now
    hit, where lexical-only misses entirely.
  - Regression guard added (`tests/unit/test_embedding_step.py`). The
    dep-free lexical baseline in `eval_baseline.json` stays the CI floor;
    the embeddings-on numbers above require the `embeddings` extra.

- **Phase 2.7 — Paraphrase eval + final tuning (DONE).** Added 12 `paraphrase`
  queries to the ground-truth set (phrased with ~zero keyword overlap with their
  target memory, so lexical recall misses and only semantic can hit). On this
  paraphrase-inclusive deterministic eval:
  - **Paraphrase recall 0.25 → 0.79 (3.2×)**, paraphrase NDCG 0.22 → 0.77 (3.5×)
    going from lexical-only to semantic at threshold 0.30.
  - Threshold sweep shows **0.30 is the NDCG knee**: paraphrase recall plateaus
    (all findable paraphrases found) at the best ranking quality; below 0.30 raw
    recall creeps up but ranking quality degrades (noise). Default set to **0.30**.
  - Fusion-weight sweep at 0.30 showed **weights have no measurable effect** on
    this eval — threshold is the only lever — so weights are left at default
    (no overfitting). Lexical baseline re-set for the 37-query set
    (NDCG 0.354); semantic reaches NDCG 0.639 overall.
