"""Storage backends for XsNeuralMemory."""

from xsneural_memory.storage.base import CoreStorage, ExtendedStorage, NeuralStorage
from xsneural_memory.storage.factory import HybridStorage, create_storage
from xsneural_memory.storage.memory_store import InMemoryStorage
from xsneural_memory.storage.shared_store import SharedStorage
from xsneural_memory.storage.shared_store_collections import SharedStorageError

# Unified SQL adapter (new — supersedes per-engine implementations)
from xsneural_memory.storage.sql import Dialect, SQLStorage
from xsneural_memory.storage.sql.postgres_dialect import PostgresDialect
from xsneural_memory.storage.sql.sqlite_dialect import SQLiteDialect
from xsneural_memory.storage.sqlite_store import SQLiteStorage

__all__ = [
    "CoreStorage",
    "Dialect",
    "ExtendedStorage",
    "HybridStorage",
    "InMemoryStorage",
    "NeuralStorage",
    "PostgresDialect",
    "SQLiteDialect",
    "SQLiteStorage",
    "SQLStorage",
    "SharedStorage",
    "SharedStorageError",
    "create_storage",
]


# Lazy imports for optional backends (avoid requiring packages for SQLite users)
def __getattr__(name: str):  # type: ignore[no-untyped-def]
    if name == "PostgreSQLStorage":
        from xsneural_memory.storage.postgres.postgres_store import PostgreSQLStorage

        return PostgreSQLStorage
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
