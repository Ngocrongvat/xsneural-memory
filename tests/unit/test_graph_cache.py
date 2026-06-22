"""Tests for the optional in-memory graph (neighbor) cache in SpreadingActivation.

Safety contract: enabling the cache must never change recall results on a
static graph, and must never serve stale adjacency after a graph mutation.
"""

from __future__ import annotations

import random

from xsneural_memory.core.brain import Brain, BrainConfig
from xsneural_memory.core.neuron import Neuron, NeuronType
from xsneural_memory.core.synapse import Synapse, SynapseType
from xsneural_memory.engine.activation import SpreadingActivation
from xsneural_memory.storage.memory_store import InMemoryStorage


async def _make_storage() -> InMemoryStorage:
    storage = InMemoryStorage()
    brain = Brain.create("test")
    await storage.save_brain(brain)
    storage.set_brain(brain.id)
    return storage


async def _add_neuron(storage: InMemoryStorage, nid: str) -> None:
    await storage.add_neuron(Neuron.create(type=NeuronType.CONCEPT, content=nid, neuron_id=nid))


async def _add_edge(storage: InMemoryStorage, src: str, dst: str, weight: float) -> None:
    await storage.add_synapse(
        Synapse.create(
            source_id=src,
            target_id=dst,
            type=SynapseType.RELATED_TO,
            weight=weight,
            synapse_id=f"{src}->{dst}",
        )
    )


async def test_graph_epoch_bumps_on_mutation() -> None:
    storage = await _make_storage()
    e0 = storage.graph_epoch
    await _add_neuron(storage, "a")
    e1 = storage.graph_epoch
    await _add_neuron(storage, "b")
    await _add_edge(storage, "a", "b", 0.5)
    e2 = storage.graph_epoch
    assert e1 > e0
    assert e2 > e1


async def test_cache_on_matches_cache_off() -> None:
    """On a static graph, enabling the cache must not change recall results."""
    storage = await _make_storage()
    rng = random.Random(1)
    ids = [f"n{i}" for i in range(25)]
    for nid in ids:
        await _add_neuron(storage, nid)
    for nid in ids:
        for tid in rng.sample(ids, k=4):
            if tid != nid:
                await _add_edge(storage, nid, tid, rng.uniform(0.4, 0.9))

    anchors = ids[:3]
    sa_off = SpreadingActivation(storage, BrainConfig(graph_cache_enabled=False))
    sa_on = SpreadingActivation(storage, BrainConfig(graph_cache_enabled=True))

    res_off, _ = await sa_off.activate(anchors)
    await sa_on.activate(anchors)  # warm the persistent cache
    res_on, _ = await sa_on.activate(anchors)  # served from cache

    assert set(res_off) == set(res_on)
    for nid in res_off:
        assert abs(res_off[nid].activation_level - res_on[nid].activation_level) < 1e-9
        assert res_off[nid].hop_distance == res_on[nid].hop_distance


async def test_cache_invalidates_after_new_synapse() -> None:
    """A new edge added after the cache warmed must still be traversed."""
    storage = await _make_storage()
    await _add_neuron(storage, "A")
    await _add_neuron(storage, "B")
    cfg = BrainConfig(graph_cache_enabled=True, activation_threshold=0.05)
    sa = SpreadingActivation(storage, cfg)

    res1, _ = await sa.activate(["A"])
    assert "B" not in res1  # no edge yet — cache warms with "A has no neighbors"

    await _add_edge(storage, "A", "B", 0.95)  # bumps graph_epoch -> invalidates

    res2, _ = await sa.activate(["A"])
    assert "B" in res2  # cache invalidated; the new edge is seen


async def test_cache_invalidates_after_weight_change() -> None:
    """Raising a synapse weight above threshold must surface after invalidation."""
    storage = await _make_storage()
    await _add_neuron(storage, "A")
    await _add_neuron(storage, "B")
    await _add_edge(storage, "A", "B", 0.05)  # too weak to pass min_weight filter
    cfg = BrainConfig(graph_cache_enabled=True, activation_threshold=0.05)
    sa = SpreadingActivation(storage, cfg)

    await sa.activate(["A"])  # warm

    # Strengthen the edge well above the get_neighbors min_weight (0.1) gate.
    await storage.update_synapse(
        Synapse.create(
            source_id="A", target_id="B", type=SynapseType.RELATED_TO,
            weight=0.95, synapse_id="A->B",
        )
    )
    res, _ = await sa.activate(["A"])
    assert "B" in res
