"""EmbeddingStep — generates and indexes vector embeddings during encode.

Runs as the last pipeline step. Embeds the anchor neuron's content and
stores the vector in both the storage vector index (for knn_search) and
in neuron metadata (for backward compatibility / migration).

Non-blocking: if the embedding provider is unavailable or fails, encoding
continues without embeddings.
"""

from __future__ import annotations

import logging
from dataclasses import replace
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from xsneural_memory.core.brain import BrainConfig
    from xsneural_memory.engine.embedding.provider import EmbeddingProvider
    from xsneural_memory.engine.pipeline import PipelineContext
    from xsneural_memory.storage.base import NeuralStorage

logger = logging.getLogger(__name__)


class EmbeddingStep:
    """Pipeline step that embeds anchor neuron content into a vector index."""

    def __init__(self, embedding_provider: EmbeddingProvider) -> None:
        self._provider = embedding_provider

    @property
    def name(self) -> str:
        return "EmbeddingStep"

    async def execute(
        self,
        ctx: PipelineContext,
        storage: NeuralStorage,
        config: BrainConfig,
    ) -> PipelineContext:
        """Embed anchor neuron and store vector."""
        anchor = ctx.anchor_neuron
        if anchor is None:
            return ctx

        try:
            vector = await self._provider.embed(anchor.content)

            # Store in vector index (if storage supports it) for fast knn_search.
            if hasattr(storage, "vector_index_add"):
                await storage.vector_index_add(anchor.id, vector)

            # Also persist the vector on the neuron so storages WITHOUT an HNSW
            # index (InMemory, plain SQLite) can run the brute-force semantic
            # scan in recall. Without this, semantic recall is a silent no-op on
            # those backends — the recall path reads ``metadata["_embedding"]``.
            updated = replace(
                anchor, metadata={**anchor.metadata, "_embedding": list(vector)}
            )
            await storage.update_neuron(updated)
            ctx.anchor_neuron = updated

        except Exception:
            logger.debug(
                "EmbeddingStep failed for neuron %s — continuing without embedding",
                anchor.id,
                exc_info=True,
            )

        return ctx
