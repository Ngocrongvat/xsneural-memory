"""XsNeural Memory CLI.

Simple command-line interface for storing and retrieving memories.

Usage:
    xsnmem remember "content"     Store a memory
    xsnmem recall "query"         Query memories
    xsnmem context                Get recent context
    xsnmem brain list             List brains
    xsnmem brain use <name>       Switch brain
"""

from xsneural_memory.cli.main import app, main

__all__ = ["app", "main"]
