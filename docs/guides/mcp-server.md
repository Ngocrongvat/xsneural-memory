# MCP Server Setup — All Editors & Clients

> **Copy-paste the config for your editor and you're done.**
> No `xsnmem init` needed — the server auto-initializes on first use.

---

## Table of Contents

- [Requirements](#requirements)
- [Claude Code (Plugin)](#claude-code-plugin--recommended)
- [Claude Code (Manual MCP)](#claude-code-manual-mcp)
- [Cursor](#cursor)
- [Windsurf (Codeium)](#windsurf-codeium)
- [VS Code](#vs-code)
- [Claude Desktop](#claude-desktop)
- [Cline](#cline)
- [Zed](#zed)
- [Google Antigravity](#google-antigravity)
- [JetBrains IDEs](#jetbrains-ides-intellij-pycharm-webstorm)
- [Gemini CLI](#gemini-cli)
- [Amazon Q Developer](#amazon-q-developer)
- [Neovim](#neovim)
- [Warp Terminal](#warp-terminal)
- [Custom / Other MCP Clients](#custom-other-mcp-clients)
- [Alternative: Python Module](#alternative-python-module-directly)
- [Alternative: Docker](#alternative-docker)
- [Environment Variables](#environment-variables)
- [Resource Usage](#resource-usage)
- [Available Tools](#available-tools)
- [Resources](#resources)
- [Agent Instructions](#agent-instructions)
- [Troubleshooting](#troubleshooting)

---

## Requirements

- **Python 3.11+**
- **pip** or **uv** package manager

```bash
# Install via pip
pip install xsneural-memory

# Or via uv (faster)
uv pip install xsneural-memory
```

> **Note:** If using `uvx` (recommended for Claude Code), you don't need to install manually — `uvx` handles it automatically.

---

## Claude Code (Plugin — Recommended)

The easiest way. One command installs everything:

```bash
/plugin marketplace add Ngocrongvat/xsneural-memory
/plugin install xsneural-memory@xsneural-memory-marketplace
```

This auto-configures the MCP server, skills, commands, agent, and hooks.

**Done.** No further setup needed.

---

## Claude Code (CLI — Recommended for Manual Setup)

The official way to add MCP servers to Claude Code:

```bash
# Global (all projects):
claude mcp add --scope user xsneural-memory -- xsnmem-mcp

# Or with uvx (no pip install needed):
claude mcp add --scope user xsneural-memory -- uvx --from xsneural-memory xsnmem-mcp

# Project-only:
claude mcp add xsneural-memory -- xsnmem-mcp
```

**Alternatively**, add to your project's `.mcp.json` manually:

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "uvx",
      "args": ["--from", "xsneural-memory", "xsnmem-mcp"]
    }
  }
}
```

Or if you installed via pip (no `uvx`):

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp"
    }
  }
}
```

> **Note:** Do NOT add MCP servers to `~/.claude/settings.json` or `~/.claude/mcp_servers.json` — Claude Code does not read MCP config from those files. Use `claude mcp add` or `.mcp.json`.

---

## Cursor

Add to `~/.cursor/mcp.json` (global) or `.cursor/mcp.json` (project):

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp"
    }
  }
}
```

**With uvx (no pip install needed):**

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "uvx",
      "args": ["--from", "xsneural-memory", "xsnmem-mcp"]
    }
  }
}
```

Restart Cursor after adding the config.

---

## Windsurf (Codeium)

Add to `~/.codeium/windsurf/mcp_config.json`:

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp"
    }
  }
}
```

**With uvx:**

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "uvx",
      "args": ["--from", "xsneural-memory", "xsnmem-mcp"]
    }
  }
}
```

Restart Windsurf after adding.

---

## VS Code

### With Continue Extension

Add to `~/.continue/config.json` under `mcpServers`:

```json
{
  "mcpServers": [
    {
      "name": "xsneural-memory",
      "command": "xsnmem-mcp"
    }
  ]
}
```

### With Copilot Chat (MCP support)

Add to VS Code `settings.json`:

```json
{
  "mcp": {
    "servers": {
      "xsneural-memory": {
        "command": "xsnmem-mcp"
      }
    }
  }
}
```

### VS Code Extension (GUI)

For a graphical experience, install the [XsNeuralMemory VS Code Extension](https://marketplace.visualstudio.com/items?itemName=neuralmem.xsneuralmemory) from the marketplace.

---

## Claude Desktop

Add to `claude_desktop_config.json`:

- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp"
    }
  }
}
```

**With uvx:**

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "uvx",
      "args": ["--from", "xsneural-memory", "xsnmem-mcp"]
    }
  }
}
```

**Windows — full path (if `xsnmem-mcp` not in PATH):**

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "python",
      "args": ["-m", "xsneural_memory.mcp"]
    }
  }
}
```

Restart Claude Desktop after adding.

---

## Cline

Add to Cline MCP settings (`cline_mcp_settings.json` in your VS Code workspace):

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp",
      "disabled": false
    }
  }
}
```

**With uvx:**

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "uvx",
      "args": ["--from", "xsneural-memory", "xsnmem-mcp"],
      "disabled": false
    }
  }
}
```

---

## Zed

Add to Zed `settings.json` (`~/.config/zed/settings.json`):

```json
{
  "language_models": {
    "mcp_servers": {
      "xsneural-memory": {
        "command": "xsnmem-mcp"
      }
    }
  }
}
```

---

## Google Antigravity

Google's AI-powered editor with built-in MCP Store.

### Option 1: MCP Store (GUI)

1. Open the **MCP Store** via the `...` dropdown at the top of the editor's agent panel
2. Browse & install servers directly
3. Authenticate if prompted

### Option 2: Custom Config (for XsNeuralMemory)

1. Open MCP Store → click **"Manage MCP Servers"**
2. Click **"View raw config"**
3. Add XsNeuralMemory to `mcp_config.json`:

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp"
    }
  }
}
```

**With uvx:**

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "uvx",
      "args": ["--from", "xsneural-memory", "xsnmem-mcp"]
    }
  }
}
```

4. Save and restart the editor.

> **Tip:** Antigravity also supports connecting to XsNeuralMemory's FastAPI server mode. Run `xsnmem serve` and connect via HTTP if you prefer server-side integration.

---

## JetBrains IDEs (IntelliJ, PyCharm, WebStorm)

JetBrains IDEs support MCP via the built-in AI Assistant or the JetBrains AI plugin.

Go to **Settings → Tools → AI Assistant → MCP Servers → Add**, or edit the config file directly:

- **Location**: `.idea/mcpServers.json` (project) or global settings

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp"
    }
  }
}
```

**With uvx:**

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "uvx",
      "args": ["--from", "xsneural-memory", "xsnmem-mcp"]
    }
  }
}
```

Restart the IDE after adding.

---

## Gemini CLI

Add to `~/.gemini/settings.json`:

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp"
    }
  }
}
```

**With uvx:**

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "uvx",
      "args": ["--from", "xsneural-memory", "xsnmem-mcp"]
    }
  }
}
```

---

## Amazon Q Developer

Add to `~/.aws/amazonq/mcp.json`:

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp"
    }
  }
}
```

**With uvx:**

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "uvx",
      "args": ["--from", "xsneural-memory", "xsnmem-mcp"]
    }
  }
}
```

---

## Neovim

With [mcp-hub.nvim](https://github.com/ravitemer/mcphub.nvim) or similar MCP plugin, add to your `mcpservers.json`:

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp"
    }
  }
}
```

Or configure in Lua:

```lua
require("mcphub").setup({
  servers = {
    ["xsneural-memory"] = {
      command = "xsnmem-mcp",
    },
  },
})
```

---

## Warp Terminal

Add to Warp's MCP config (`~/.warp/mcp.json`):

```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "xsnmem-mcp"
    }
  }
}
```

---

## Custom / Other MCP Clients

XsNeuralMemory uses **stdio transport** (JSON-RPC 2.0 over stdin/stdout). Any MCP-compatible client can connect:

```json
{
  "name": "xsneural-memory",
  "transport": "stdio",
  "command": "xsnmem-mcp"
}
```

Or with explicit Python:

```json
{
  "name": "xsneural-memory",
  "transport": "stdio",
  "command": "python",
  "args": ["-m", "xsneural_memory.mcp"]
}
```

---

## Alternative: Python Module Directly

If `xsnmem-mcp` is not in your PATH, use the Python module:

```json
{
  "xsneural-memory": {
    "command": "python",
    "args": ["-m", "xsneural_memory.mcp"]
  }
}
```

**macOS/Linux with specific Python:**

```json
{
  "xsneural-memory": {
    "command": "python3",
    "args": ["-m", "xsneural_memory.mcp"]
  }
}
```

**Windows with full path:**

```json
{
  "xsneural-memory": {
    "command": "C:\\Users\\YOU\\AppData\\Local\\Programs\\Python\\Python312\\python.exe",
    "args": ["-m", "xsneural_memory.mcp"]
  }
}
```

---

## Alternative: Docker

```bash
docker run -i --rm -v xsneuralmemory:/root/.xsneuralmemory ghcr.io/Ngocrongvat/xsneural-memory:latest xsnmem-mcp
```

```json
{
  "xsneural-memory": {
    "command": "docker",
    "args": [
      "run", "-i", "--rm",
      "-v", "xsneuralmemory:/root/.xsneuralmemory",
      "ghcr.io/Ngocrongvat/xsneural-memory:latest",
      "xsnmem-mcp"
    ]
  }
}
```

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `NEURALMEMORY_BRAIN` | `"default"` | Brain name to use |
| `NEURALMEMORY_DATA_DIR` | `~/.xsneuralmemory` | Data directory |
| `NEURAL_MEMORY_DEBUG` | `0` | Enable debug logging (`1` to enable) |
| `MEM0_API_KEY` | — | Mem0 API key (for import) |
| `COGNEE_API_KEY` | — | Cognee API key (for import) |

**Example with custom brain:**

```json
{
  "xsneural-memory": {
    "command": "xsnmem-mcp",
    "env": {
      "NEURALMEMORY_BRAIN": "work"
    }
  }
}
```

---

## Resource Usage

| Metric | Value |
|--------|-------|
| **RAM (idle)** | ~12-15 MB |
| **RAM (active, small brain)** | ~30-35 MB |
| **RAM (active, large brain)** | ~55-60 MB |
| **CPU** | Near 0% when idle |
| **Disk** | ~1-50 MB per brain (SQLite) |
| **Startup time** | < 2 seconds |

XsNeuralMemory is lightweight — it won't slow down your editor.

---

## Available Tools

**3 tools you need. 42 the agent handles automatically.**

63 tools are available, but most users only interact with three:

### Essential (You Use These)

| Tool | What You Do |
|------|-------------|
| `nmem_remember` | Tell the agent to remember something — auto-detects type, tags, connections |
| `nmem_recall` | Ask the agent to recall — spreading activation surfaces related memories |
| `nmem_health` | Check brain health — purity score, grade (A-F), actionable fix suggestions |

### Agent-Managed (Transparent)

These tools fire automatically via MCP instructions and hooks — you don't need to call them:

| Tool | When It Fires |
|------|---------------|
| `nmem_context` | Session start — loads recent context |
| `nmem_session` | Tracks task/feature/progress throughout session |
| `nmem_recap` | Session start — restores saved context |
| `nmem_auto` | Session end — captures remaining insights |
| `nmem_suggest` | During recall — autocomplete from brain |
| `nmem_habits` | Periodically — suggests workflow improvements |
| `nmem_stats` | On demand — brain statistics |
| `nmem_tool_stats` | On demand — tool usage analytics |
| `nmem_alerts` | On health check — surfaces warnings |

### Power User (Opt-In)

#### Knowledge Base

| Tool | Description |
|------|-------------|
| `nmem_train` | Train brain from docs (PDF, DOCX, PPTX, HTML, JSON, XLSX, CSV, MD) |
| `nmem_train_db` | Train brain from database schema |
| `nmem_index` | Index codebase for code-aware recall |
| `nmem_pin` | Pin/unpin memories (pinned = permanent, skip decay) |

#### Cognitive Reasoning

| Tool | Description |
|------|-------------|
| `nmem_hypothesize` | Create hypotheses with Bayesian confidence tracking |
| `nmem_evidence` | Submit evidence for/against — auto-updates confidence |
| `nmem_predict` | Falsifiable predictions with deadlines |
| `nmem_verify` | Verify predictions correct/wrong — propagates to hypotheses |
| `nmem_cognitive` | Hot index: ranked active hypotheses + predictions |
| `nmem_gaps` | Knowledge gap detection and tracking |
| `nmem_schema` | Schema evolution: evolve hypotheses via SUPERSEDES chain |
| `nmem_explain` | Trace shortest path between two concepts |

#### Analytics & Narrative

| Tool | Description |
|------|-------------|
| `nmem_evolution` | Brain evolution metrics (maturation, plasticity) |
| `nmem_narrative` | Generate timeline/topic/causal narratives |
| `nmem_review` | Spaced repetition reviews (Leitner box system) |
| `nmem_drift` | Detect and manage semantic drift in tags |

### Admin (Maintenance)

| Tool | Description |
|------|-------------|
| `nmem_edit` | Edit memory type, content, or priority |
| `nmem_forget` | Soft delete (set expiry) or hard delete |
| `nmem_todo` | Quick TODO with 30-day expiry |
| `nmem_eternal` | Save project context, decisions, instructions |
| `nmem_version` | Brain version control (snapshot, rollback, diff) |
| `nmem_transplant` | Copy memories between brains |
| `nmem_conflicts` | View and resolve memory conflicts |
| `nmem_import` | Import from ChromaDB, Mem0, Cognee, Graphiti, LlamaIndex |
| `nmem_sync` | Cloud sync: push, pull, full, or seed |
| `nmem_sync_status` | Show pending changes, devices, last sync |
| `nmem_sync_config` | Configure hub URL, auto-sync, conflict strategy |
| `nmem_telegram_backup` | Send brain backup to Telegram |

---

## Tool Tiers

By default all 63 tools are exposed on every API turn. If you want to reduce token overhead, configure a **tool tier** in `~/.xsneuralmemory/config.toml`:

```toml
[tool_tier]
tier = "standard"   # minimal | standard | full
```

Or via CLI:

```bash
xsnmem config tier --show       # show current tier
xsnmem config tier standard     # set to standard
xsnmem config tier full         # reset to full
```

| Tier | Tools | Est. Tokens | Savings |
|------|-------|-------------|---------|
| `full` (default) | 26 | ~3,800 | — |
| `standard` | 8 | ~1,400 | ~63% |
| `minimal` | 4 | ~700 | ~82% |

**Tier contents:**

- **minimal** — `remember`, `recall`, `context`, `recap`
- **standard** — minimal + `todo`, `session`, `auto`, `eternal`
- **full** — all 63 tools

> Hidden tools remain callable — only the schema listing changes. If the AI model already knows a tool name, it can still call it even when the tool is not exposed in `tools/list`.

---

## Resources

The MCP server provides resources for system prompts:

| Resource URI | Description |
|-------------|-------------|
| `xsneuralmemory://prompt/system` | Full system prompt for AI assistants |
| `xsneuralmemory://prompt/compact` | Compact version for token-limited contexts |

### Get MCP Config via CLI

```bash
xsnmem mcp-config
```

### View System Prompt via CLI

```bash
xsnmem prompt            # Full prompt
xsnmem prompt --compact  # Compact version
xsnmem prompt --json     # As JSON
```

---

## Agent Instructions

Copy these instructions into your project's `CLAUDE.md` (for Claude Code) or `.cursorrules` (for Cursor) to teach your AI assistant how to use XsNeuralMemory proactively.

### For Claude Code

See [`docs/agent-instructions/CLAUDE.md`](../agent-instructions/CLAUDE.md) for the full template.

### For Cursor

See [`docs/agent-instructions/.cursorrules`](../agent-instructions/.cursorrules) for the full template.

### Quick Version (any editor)

```markdown
## Memory System — XsNeuralMemory

This workspace uses XsNeuralMemory for persistent memory.
Use nmem_* MCP tools PROACTIVELY.

### Session Start (ALWAYS)
1. nmem_recap() — Resume context
2. nmem_context(limit=20, fresh_only=true) — Recent memories
3. nmem_session(action="get") — Current task

### Auto-Remember
- Decision made → nmem_remember(content="...", type="decision", priority=7)
- Bug fixed → nmem_remember(content="...", type="error", priority=7)
- TODO found → nmem_todo(task="...", priority=6)

### Auto-Recall
Before asking user → nmem_recall(query="<topic>", depth=1)

### Session End
nmem_auto(action="process", text="<session summary>")
nmem_session(action="set", feature="...", progress=0.8)
```

---

## Troubleshooting

### "xsnmem-mcp" not found

```bash
# Check if installed
pip show xsneural-memory

# Check if xsnmem-mcp is in PATH
which xsnmem-mcp    # macOS/Linux
where xsnmem-mcp    # Windows

# If not found, use Python module instead
python -m xsneural_memory.mcp
```

### Tools not appearing in editor

1. Verify the MCP config file path is correct for your editor
2. Restart the editor completely
3. Check editor logs for MCP connection errors
4. Test manually: `echo '{"jsonrpc":"2.0","method":"tools/list","id":1}' | xsnmem-mcp`

### Python version mismatch

```bash
# XsNeuralMemory requires Python 3.11+
python --version

# If you have multiple Python versions, specify the full path
```

### Windows: encoding errors

XsNeuralMemory handles Windows stdio encoding automatically. If you still see encoding issues:

```json
{
  "xsneural-memory": {
    "command": "python",
    "args": ["-m", "xsneural_memory.mcp"],
    "env": {
      "PYTHONIOENCODING": "utf-8"
    }
  }
}
```

### Permission denied (macOS/Linux)

```bash
chmod +x $(which xsnmem-mcp)
```

### uvx not found

```bash
# Install uv first
pip install uv

# Or use pipx
pipx install xsneural-memory
```

### Debug mode

```bash
# Run with debug logging
NEURAL_MEMORY_DEBUG=1 xsnmem-mcp
```

### Reset to fresh state

```bash
# macOS/Linux
rm -rf ~/.xsneuralmemory

# Windows
rmdir /s /q %USERPROFILE%\.xsneuralmemory
```

---

## Quick Reference

| Editor | Config File | Config Format |
|--------|-------------|---------------|
| **Claude Code** | `claude mcp add` or `.mcp.json` | `{ "mcpServers": { ... } }` |
| **Cursor** | `~/.cursor/mcp.json` | `{ "mcpServers": { ... } }` |
| **Windsurf** | `~/.codeium/windsurf/mcp_config.json` | `{ "mcpServers": { ... } }` |
| **Claude Desktop** | See [path above](#claude-desktop) | `{ "mcpServers": { ... } }` |
| **VS Code (Continue)** | `~/.continue/config.json` | `{ "mcpServers": [ ... ] }` |
| **VS Code (Copilot)** | VS Code `settings.json` | `{ "mcp": { "servers": { ... } } }` |
| **Cline** | `cline_mcp_settings.json` | `{ "mcpServers": { ... } }` |
| **Zed** | `~/.config/zed/settings.json` | `{ "language_models": { "mcp_servers": { ... } } }` |
| **Antigravity** | `mcp_config.json` (via MCP Store) | `{ "mcpServers": { ... } }` |
| **JetBrains** | `.idea/mcpServers.json` | `{ "mcpServers": { ... } }` |
| **Gemini CLI** | `~/.gemini/settings.json` | `{ "mcpServers": { ... } }` |
| **Amazon Q** | `~/.aws/amazonq/mcp.json` | `{ "mcpServers": { ... } }` |
| **Neovim** | `mcpservers.json` (plugin-dependent) | `{ "mcpServers": { ... } }` |
| **Warp** | `~/.warp/mcp.json` | `{ "mcpServers": { ... } }` |

**Minimum config for any editor:**

```json
{
  "xsneural-memory": {
    "command": "xsnmem-mcp"
  }
}
```

That's it. Copy, paste, restart. Done.
