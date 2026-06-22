"""XsNeuralMemory - Reflex-based memory system for AI agents.

Symbols at package level (Brain, Neuron, MemoryEncoder, ...) are lazily
imported on first attribute access via PEP 562 ``__getattr__``. This keeps
``import xsneural_memory`` cheap so cold-start callers (hooks, CLI startup)
do not pay the ~200ms cost of loading the full engine + storage stack.

All public symbols remain accessible exactly as before:
    >>> from xsneural_memory import Brain        # lazy
    >>> import xsneural_memory; xsneural_memory.Brain  # lazy
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

__version__ = "4.58.0"

# Map public name -> (module, attribute) for lazy resolution.
_LAZY: dict[str, tuple[str, str]] = {
    "Brain": ("xsneural_memory.core.brain", "Brain"),
    "BrainConfig": ("xsneural_memory.core.brain", "BrainConfig"),
    "BrainMode": ("xsneural_memory.core.brain_mode", "BrainMode"),
    "BrainModeConfig": ("xsneural_memory.core.brain_mode", "BrainModeConfig"),
    "SharedConfig": ("xsneural_memory.core.brain_mode", "SharedConfig"),
    "SyncStrategy": ("xsneural_memory.core.brain_mode", "SyncStrategy"),
    "Fiber": ("xsneural_memory.core.fiber", "Fiber"),
    "Neuron": ("xsneural_memory.core.neuron", "Neuron"),
    "NeuronState": ("xsneural_memory.core.neuron", "NeuronState"),
    "NeuronType": ("xsneural_memory.core.neuron", "NeuronType"),
    "Direction": ("xsneural_memory.core.synapse", "Direction"),
    "Synapse": ("xsneural_memory.core.synapse", "Synapse"),
    "SynapseType": ("xsneural_memory.core.synapse", "SynapseType"),
    "TransplantFilter": ("xsneural_memory.engine.brain_transplant", "TransplantFilter"),
    "TransplantResult": ("xsneural_memory.engine.brain_transplant", "TransplantResult"),
    "BrainVersion": ("xsneural_memory.engine.brain_versioning", "BrainVersion"),
    "VersionDiff": ("xsneural_memory.engine.brain_versioning", "VersionDiff"),
    "VersioningEngine": ("xsneural_memory.engine.brain_versioning", "VersioningEngine"),
    "EncodingResult": ("xsneural_memory.engine.encoder", "EncodingResult"),
    "MemoryEncoder": ("xsneural_memory.engine.encoder", "MemoryEncoder"),
    "CoActivation": ("xsneural_memory.engine.reflex_activation", "CoActivation"),
    "ReflexActivation": ("xsneural_memory.engine.reflex_activation", "ReflexActivation"),
    "DepthLevel": ("xsneural_memory.engine.retrieval", "DepthLevel"),
    "ReflexPipeline": ("xsneural_memory.engine.retrieval", "ReflexPipeline"),
    "RetrievalResult": ("xsneural_memory.engine.retrieval", "RetrievalResult"),
}


def __getattr__(name: str) -> Any:
    if name in _LAZY:
        import importlib

        module_path, attr_name = _LAZY[name]
        module = importlib.import_module(module_path)
        value = getattr(module, attr_name)
        globals()[name] = value
        return value
    raise AttributeError(f"module 'xsneural_memory' has no attribute {name!r}")


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(_LAZY))


if TYPE_CHECKING:
    from xsneural_memory.core.brain import Brain, BrainConfig
    from xsneural_memory.core.brain_mode import (
        BrainMode,
        BrainModeConfig,
        SharedConfig,
        SyncStrategy,
    )
    from xsneural_memory.core.fiber import Fiber
    from xsneural_memory.core.neuron import Neuron, NeuronState, NeuronType
    from xsneural_memory.core.synapse import Direction, Synapse, SynapseType
    from xsneural_memory.engine.brain_transplant import TransplantFilter, TransplantResult
    from xsneural_memory.engine.brain_versioning import BrainVersion, VersionDiff, VersioningEngine
    from xsneural_memory.engine.encoder import EncodingResult, MemoryEncoder
    from xsneural_memory.engine.reflex_activation import CoActivation, ReflexActivation
    from xsneural_memory.engine.retrieval import DepthLevel, ReflexPipeline, RetrievalResult


__all__ = [
    "__version__",
    "Brain",
    "BrainConfig",
    "BrainMode",
    "BrainModeConfig",
    "BrainVersion",
    "CoActivation",
    "DepthLevel",
    "Direction",
    "EncodingResult",
    "Fiber",
    "MemoryEncoder",
    "Neuron",
    "NeuronState",
    "NeuronType",
    "ReflexActivation",
    "ReflexPipeline",
    "RetrievalResult",
    "SharedConfig",
    "Synapse",
    "SynapseType",
    "SyncStrategy",
    "TransplantFilter",
    "TransplantResult",
    "VersionDiff",
    "VersioningEngine",
]
