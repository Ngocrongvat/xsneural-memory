"""Quantitative recall-quality eval harness (Phase 0 of the super roadmap).

Encodes the labeled ground-truth dataset, runs each query through the real
ReflexPipeline, maps retrieved fibers back to ground-truth IDs, and reports
precision / recall / MRR / NDCG@k plus latency. Writes a baseline JSON so
future changes can be checked for regressions — this is the measurement
backbone that lets every later breakthrough be *proven*, not asserted.

Usage:
    python benchmarks/eval_recall.py            # run + print report
    python benchmarks/eval_recall.py --save     # also write the baseline
    python benchmarks/eval_recall.py --check     # exit 1 if below baseline
"""

from __future__ import annotations

import argparse
import asyncio
import json
import statistics
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from ground_truth import MEMORIES, QUERIES  # noqa: E402
from metrics import BenchmarkReport, evaluate_query  # noqa: E402

from xsneural_memory.core.brain import Brain, BrainConfig  # noqa: E402
from xsneural_memory.engine.encoder import MemoryEncoder  # noqa: E402
from xsneural_memory.engine.retrieval import DepthLevel, ReflexPipeline  # noqa: E402
from xsneural_memory.storage.memory_store import InMemoryStorage  # noqa: E402

def _install_deterministic_ids() -> None:
    """Patch the core entities' uuid4 with a fresh deterministic counter.

    The encoder assigns random uuid4 ids to neurons/synapses/fibers; ranking
    ties then resolve by id order, so each fresh encode produced different
    recall. Seeding ids makes the eval reproducible — a reliable gate. (No
    effect on production, where a persisted brain keeps stable ids.)
    """
    import itertools
    import uuid

    import xsneural_memory.core.fiber as _fib
    import xsneural_memory.core.neuron as _neu
    import xsneural_memory.core.synapse as _syn

    counter = itertools.count(1)
    for mod in (_neu, _syn, _fib):
        mod.uuid4 = lambda: uuid.UUID(int=next(counter))  # type: ignore[attr-defined]


BASE_DATE = datetime(2024, 1, 1)  # noqa: DTZ001 — synthetic timeline for eval
BASELINE_PATH = Path(__file__).resolve().parent / "eval_baseline.json"
# Regression tolerance: a metric may dip this much vs baseline before --check fails.
TOLERANCE = 0.02


async def run_eval(
    k: int = 5,
    depth: DepthLevel = DepthLevel.DEEP,
    config: BrainConfig | None = None,
) -> tuple[BenchmarkReport, list[float]]:
    """Encode the ground-truth set, run every query, return (report, latencies_ms)."""
    _install_deterministic_ids()
    storage = InMemoryStorage()
    brain = Brain.create("eval", config=config)
    await storage.save_brain(brain)
    storage.set_brain(brain.id)

    encoder = MemoryEncoder(storage, brain.config)
    pipeline = ReflexPipeline(storage, brain.config)

    # A fiber is a neuron-binding with no raw-content field, and its id is not
    # stable across encode -> recall. So we map by content: each ground-truth
    # memory's text appears verbatim in the context the agent receives, which
    # also makes this a true end-to-end recall-quality measure.
    content_map = [(m.content.lower().strip(), m.id) for m in MEMORIES]
    for m in MEMORIES:
        ts = BASE_DATE + timedelta(days=m.day_offset)
        await encoder.encode(m.content, timestamp=ts, tags=set(m.tags))

    report = BenchmarkReport()
    latencies: list[float] = []
    for q in QUERIES:
        t0 = time.perf_counter()
        result = await pipeline.query(q.query, depth=depth)
        latencies.append((time.perf_counter() - t0) * 1000)

        # Rank ground-truth memories by first appearance in the returned context.
        ctx = result.context.lower()
        hits = [(ctx.find(content), gid) for content, gid in content_map if content in ctx]
        hits.sort(key=lambda x: x[0])
        seen: set[str] = set()
        retrieved: list[str] = []
        for _pos, gid in hits:
            if gid not in seen:
                seen.add(gid)
                retrieved.append(gid)

        report.query_metrics.append(
            evaluate_query(q.query, q.category, retrieved, q.expected_ids, k)
        )

    report.compute_aggregates()
    return report, latencies


def _summary(report: BenchmarkReport, latencies: list[float], k: int) -> dict:
    return {
        "k": k,
        "n_queries": len(report.query_metrics),
        "mean_precision": round(report.mean_precision, 4),
        "mean_recall": round(report.mean_recall, 4),
        "mrr": round(report.mrr, 4),
        "mean_ndcg": round(report.mean_ndcg, 4),
        "latency_median_ms": round(statistics.median(latencies), 2),
        "latency_p95_ms": round(sorted(latencies)[int(len(latencies) * 0.95)], 2),
        "category_breakdown": {
            c: {k2: round(v2, 4) for k2, v2 in vals.items()}
            for c, vals in report.category_breakdown.items()
        },
    }


def _print_report(s: dict) -> None:
    print(f"\nRecall-quality eval — {s['n_queries']} queries @k={s['k']}\n")
    print(f"  precision@{s['k']} : {s['mean_precision']}")
    print(f"  recall@{s['k']}    : {s['mean_recall']}")
    print(f"  MRR           : {s['mrr']}")
    print(f"  NDCG@{s['k']}      : {s['mean_ndcg']}")
    print(f"  latency       : median {s['latency_median_ms']} ms / p95 {s['latency_p95_ms']} ms")
    print("\n  by category:")
    for cat, vals in sorted(s["category_breakdown"].items()):
        print(
            f"    {cat:12} p={vals['precision']:.2f} r={vals['recall']:.2f} "
            f"mrr={vals['mrr']:.2f} ndcg={vals['ndcg']:.2f} (n={int(vals['count'])})"
        )


def _check(current: dict) -> int:
    if not BASELINE_PATH.exists():
        print("No baseline to check against. Run with --save first.")
        return 1
    base = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    regressed = False
    for metric in ("mean_precision", "mean_recall", "mrr", "mean_ndcg"):
        delta = current[metric] - base.get(metric, 0)
        flag = "OK " if delta >= -TOLERANCE else "REGRESSED"
        if delta < -TOLERANCE:
            regressed = True
        print(f"  {metric:15} base={base.get(metric)} now={current[metric]} (d={delta:+.4f}) {flag}")
    return 1 if regressed else 0


async def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--save", action="store_true", help="write the baseline JSON")
    ap.add_argument("--check", action="store_true", help="exit 1 if below baseline")
    ap.add_argument("--k", type=int, default=5)
    args = ap.parse_args()

    report, latencies = await run_eval(k=args.k)
    s = _summary(report, latencies, args.k)
    _print_report(s)

    if args.save:
        BASELINE_PATH.write_text(json.dumps(s, indent=2), encoding="utf-8")
        print(f"\nWrote baseline to {BASELINE_PATH.name}")
    if args.check:
        print("\nRegression check vs baseline:")
        return _check(s)
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
