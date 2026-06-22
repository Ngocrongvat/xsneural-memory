"""Focused micro-benchmark for the spreading-activation hot path.

Unlike ``stress_at_scale.py`` (which times the full encode/recall/consolidate
pipeline), this builds a *controlled synthetic graph* directly via the storage
layer and times ``SpreadingActivation.activate()`` in isolation, so the numbers
reflect the traversal cost rather than NLP/encoding overhead.

Usage::

    python benchmarks/bench_activation.py
    BENCH_NODES=5000 BENCH_DEGREE=12 BENCH_ITERS=300 python benchmarks/bench_activation.py

Reports median / p95 / mean latency and throughput (activations/sec) for both
``abstraction_constraint`` disabled (default recall) and enabled (the path the
hot-loop invariant hoist optimises).
"""

from __future__ import annotations

import asyncio
import os
import random
import statistics
import sys
import time
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from xsneural_memory.core.brain import Brain, BrainConfig
from xsneural_memory.core.neuron import Neuron, NeuronType
from xsneural_memory.core.synapse import Synapse, SynapseType
from xsneural_memory.engine.activation import SpreadingActivation
from xsneural_memory.storage.sql import SQLStorage
from xsneural_memory.storage.sql.sqlite_dialect import SQLiteDialect


async def build_graph(storage: SQLiteStorage, n_nodes: int, degree: int) -> list[str]:
    """Create n_nodes neurons, each with ~degree random outgoing synapses."""
    random.seed(42)
    ids = [f"n{i:06d}" for i in range(n_nodes)]

    for nid in ids:
        await storage.add_neuron(
            Neuron.create(type=NeuronType.CONCEPT, content=f"concept {nid}", neuron_id=nid)
        )

    for nid in ids:
        targets = random.sample(ids, k=min(degree, n_nodes - 1))
        for tid in targets:
            if tid == nid:
                continue
            await storage.add_synapse(
                Synapse.create(
                    source_id=nid,
                    target_id=tid,
                    type=SynapseType.RELATED_TO,
                    weight=random.uniform(0.3, 0.9),
                )
            )
    return ids


async def time_activation(
    storage: SQLiteStorage,
    config: BrainConfig,
    ids: list[str],
    iters: int,
) -> dict[str, float]:
    """Run `iters` activations from random 3-anchor sets; return latency stats."""
    sa = SpreadingActivation(storage=storage, config=config)
    rng = random.Random(7)
    times: list[float] = []
    total_results = 0

    # Warm-up (prime caches, JIT-free but fills OS/page caches)
    for _ in range(5):
        anchors = rng.sample(ids, k=3)
        await sa.activate(anchors)

    for _ in range(iters):
        anchors = rng.sample(ids, k=3)
        t0 = time.perf_counter()
        results, _trace = await sa.activate(anchors)
        times.append((time.perf_counter() - t0) * 1000)
        total_results += len(results)

    times.sort()
    return {
        "median_ms": round(statistics.median(times), 3),
        "p95_ms": round(times[int(len(times) * 0.95)], 3),
        "mean_ms": round(statistics.mean(times), 3),
        "throughput_per_s": round(iters / (sum(times) / 1000), 1),
        "avg_neurons": round(total_results / iters, 1),
    }


async def main() -> None:
    n_nodes = int(os.environ.get("BENCH_NODES", "3000"))
    degree = int(os.environ.get("BENCH_DEGREE", "10"))
    iters = int(os.environ.get("BENCH_ITERS", "300"))

    print(f"Graph: {n_nodes:,} neurons, ~{degree} synapses each, {iters} activations\n")

    with TemporaryDirectory(prefix="xsnmem_bench_act_") as tmpdir:
        storage = SQLStorage(SQLiteDialect(os.path.join(tmpdir, "bench.db")))
        await storage.initialize()

        for label, cache in (("graph-cache OFF", False), ("graph-cache ON", True)):
            config = BrainConfig(
                activation_threshold=0.15,
                max_spread_hops=4,
                graph_cache_enabled=cache,
            )
            brain = Brain.create(name=f"bench-{label}", config=config)
            await storage.save_brain(brain)
            storage.set_brain(brain.id)

            ids = await build_graph(storage, n_nodes, degree)
            stats = await time_activation(storage, config, ids, iters)
            print(
                f"{label:>16}:  median={stats['median_ms']:>7} ms  "
                f"p95={stats['p95_ms']:>7} ms  mean={stats['mean_ms']:>7} ms  "
                f"throughput={stats['throughput_per_s']:>7}/s  "
                f"avg_neurons={stats['avg_neurons']}"
            )

        await storage.close()


if __name__ == "__main__":
    asyncio.run(main())
