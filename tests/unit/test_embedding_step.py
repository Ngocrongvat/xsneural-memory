"""EmbeddingStep must persist the vector to neuron metadata.

Regression guard: it previously only called storage.vector_index_add() (absent
on InMemory/plain SQLite), so `_embedding` was never stored and the recall
brute-force semantic scan was a silent no-op.
"""

from __future__ import annotations

from typing import Any

from xsneural_memory.core.brain import Brain
from xsneural_memory.core.neuron import Neuron, NeuronType
from xsneural_memory.engine.steps.embedding_step import EmbeddingStep
from xsneural_memory.storage.memory_store import InMemoryStorage


class _FakeProvider:
    async def embed(self, text: str) -> list[float]:
        return [0.1, 0.2, 0.3]

    async def similarity(self, a: list[float], b: list[float]) -> float:
        return 1.0


class _Ctx:
    def __init__(self, neuron: Neuron) -> None:
        self.anchor_neuron: Any = neuron


async def test_embedding_step_persists_vector_to_metadata() -> None:
    storage = InMemoryStorage()
    brain = Brain.create("t")
    await storage.save_brain(brain)
    storage.set_brain(brain.id)
    neuron = Neuron.create(type=NeuronType.CONCEPT, content="hello world", neuron_id="n1")
    await storage.add_neuron(neuron)

    await EmbeddingStep(_FakeProvider()).execute(_Ctx(neuron), storage, brain.config)

    stored = await storage.get_neuron("n1")
    assert stored is not None
    assert stored.metadata.get("_embedding") == [0.1, 0.2, 0.3]


async def test_embedding_step_no_anchor_is_noop() -> None:
    storage = InMemoryStorage()
    brain = Brain.create("t")
    await storage.save_brain(brain)
    storage.set_brain(brain.id)

    class _EmptyCtx:
        anchor_neuron = None

    # Should not raise when there is no anchor neuron.
    ctx = _EmptyCtx()
    out = await EmbeddingStep(_FakeProvider()).execute(ctx, storage, brain.config)  # type: ignore[arg-type]
    assert out is ctx
