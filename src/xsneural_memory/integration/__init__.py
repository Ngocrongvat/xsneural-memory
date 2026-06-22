"""External source integration layer for XsNeuralMemory.

Import memories from competing systems (ChromaDB, Mem0, Graphiti, etc.)
into XsNeuralMemory's neuron/synapse/fiber graph.
"""

from xsneural_memory.integration.adapter import SourceAdapter
from xsneural_memory.integration.mapper import MappingResult, RecordMapper
from xsneural_memory.integration.models import (
    ExternalRecord,
    ExternalRelationship,
    ImportResult,
    SourceCapability,
    SourceSystemType,
    SyncState,
)
from xsneural_memory.integration.sync_engine import SyncEngine

__all__ = [
    "ExternalRecord",
    "ExternalRelationship",
    "ImportResult",
    "MappingResult",
    "RecordMapper",
    "SourceAdapter",
    "SourceCapability",
    "SourceSystemType",
    "SyncEngine",
    "SyncState",
]
