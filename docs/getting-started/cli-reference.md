# CLI Reference

Complete reference for the `xsnmem` command-line interface.
**82 commands** available.

!!! tip
    Run `xsnmem --help` or `xsnmem <command> --help` for the latest usage info.

## Table of Contents

- [Memory Operations](#memory)
  - [`xsnmem remember`](#xsnmem-remember)
  - [`xsnmem recall`](#xsnmem-recall)
  - [`xsnmem context`](#xsnmem-context)
  - [`xsnmem todo`](#xsnmem-todo)
  - [`xsnmem q`](#xsnmem-q)
  - [`xsnmem a`](#xsnmem-a)
  - [`xsnmem last`](#xsnmem-last)
  - [`xsnmem today`](#xsnmem-today)
- [Brain Management](#brain)
  - [`xsnmem brain list`](#xsnmem-brain-list)
  - [`xsnmem brain use`](#xsnmem-brain-use)
  - [`xsnmem brain create`](#xsnmem-brain-create)
  - [`xsnmem brain export`](#xsnmem-brain-export)
  - [`xsnmem brain import`](#xsnmem-brain-import)
  - [`xsnmem brain delete`](#xsnmem-brain-delete)
  - [`xsnmem brain health`](#xsnmem-brain-health)
  - [`xsnmem brain transplant`](#xsnmem-brain-transplant)
- [Information & Diagnostics](#info)
  - [`xsnmem stats`](#xsnmem-stats)
  - [`xsnmem status`](#xsnmem-status)
  - [`xsnmem health`](#xsnmem-health)
  - [`xsnmem check`](#xsnmem-check)
  - [`xsnmem doctor`](#xsnmem-doctor)
  - [`xsnmem dashboard`](#xsnmem-dashboard)
  - [`xsnmem ui`](#xsnmem-ui)
  - [`xsnmem graph`](#xsnmem-graph)
- [Training & Import/Export](#training)
  - [`xsnmem train`](#xsnmem-train)
  - [`xsnmem index`](#xsnmem-index)
  - [`xsnmem import`](#xsnmem-import)
  - [`xsnmem export`](#xsnmem-export)
- [Configuration & Setup](#config)
  - [`xsnmem init`](#xsnmem-init)
  - [`xsnmem setup`](#xsnmem-setup)
  - [`xsnmem mcp-config`](#xsnmem-mcp-config)
  - [`xsnmem prompt`](#xsnmem-prompt)
  - [`xsnmem hooks`](#xsnmem-hooks)
  - [`xsnmem config preset`](#xsnmem-config-preset)
  - [`xsnmem config tier`](#xsnmem-config-tier)
  - [`xsnmem install-skills`](#xsnmem-install-skills)
- [Server & MCP](#server)
  - [`xsnmem serve`](#xsnmem-serve)
  - [`xsnmem mcp`](#xsnmem-mcp)
- [Maintenance](#maintenance)
  - [`xsnmem decay`](#xsnmem-decay)
  - [`xsnmem consolidate`](#xsnmem-consolidate)
  - [`xsnmem cleanup`](#xsnmem-cleanup)
  - [`xsnmem flush`](#xsnmem-flush)
- [Project Management](#project)
  - [`xsnmem project create`](#xsnmem-project-create)
  - [`xsnmem project list`](#xsnmem-project-list)
  - [`xsnmem project show`](#xsnmem-project-show)
  - [`xsnmem project delete`](#xsnmem-project-delete)
  - [`xsnmem project extend`](#xsnmem-project-extend)
- [Advanced Features](#advanced)
  - [`xsnmem shared enable`](#xsnmem-shared-enable)
  - [`xsnmem shared disable`](#xsnmem-shared-disable)
  - [`xsnmem shared status`](#xsnmem-shared-status)
  - [`xsnmem shared test`](#xsnmem-shared-test)
  - [`xsnmem shared sync`](#xsnmem-shared-sync)
  - [`xsnmem habits list`](#xsnmem-habits-list)
  - [`xsnmem habits show`](#xsnmem-habits-show)
  - [`xsnmem habits clear`](#xsnmem-habits-clear)
  - [`xsnmem habits status`](#xsnmem-habits-status)
  - [`xsnmem version create`](#xsnmem-version-create)
  - [`xsnmem version list`](#xsnmem-version-list)
  - [`xsnmem version rollback`](#xsnmem-version-rollback)
  - [`xsnmem version diff`](#xsnmem-version-diff)
  - [`xsnmem telegram status`](#xsnmem-telegram-status)
  - [`xsnmem telegram test`](#xsnmem-telegram-test)
  - [`xsnmem telegram backup`](#xsnmem-telegram-backup)
  - [`xsnmem list`](#xsnmem-list)
  - [`xsnmem migrate`](#xsnmem-migrate)
  - [`xsnmem update`](#xsnmem-update)
- [Other](#other)
  - [`xsnmem edit`](#xsnmem-edit)
  - [`xsnmem forget`](#xsnmem-forget)
  - [`xsnmem lifecycle`](#xsnmem-lifecycle)
  - [`xsnmem pin`](#xsnmem-pin)
  - [`xsnmem shared activate`](#xsnmem-shared-activate)
  - [`xsnmem show`](#xsnmem-show)
  - [`xsnmem storage status`](#xsnmem-storage-status)
  - [`xsnmem storage switch`](#xsnmem-storage-switch)
  - [`xsnmem sync activate`](#xsnmem-sync-activate)
  - [`xsnmem sync disable`](#xsnmem-sync-disable)
  - [`xsnmem sync enable`](#xsnmem-sync-enable)
  - [`xsnmem sync status`](#xsnmem-sync-status)
  - [`xsnmem sync sync`](#xsnmem-sync-sync)
  - [`xsnmem sync test`](#xsnmem-sync-test)
  - [`xsnmem unpin`](#xsnmem-unpin)
  - [`xsnmem watch`](#xsnmem-watch)

---

## Memory Operations {#memory}

### `xsnmem remember`

Store a new memory (type auto-detected if not specified).

```
xsnmem remember [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `content` | text | No | `` | (positional argument) |
| `--tag / -t` | text | No | — | Tags for the memory |
| `--type / -T` | text | No | — | Memory type: fact, decision, preference, todo, insight, context, instruction, error, workflow, reference (auto-detect... |
| `--priority / -p` | integer | No | — | Priority 0-10 (0=lowest, 5=normal, 10=critical) |
| `--expires / -e` | integer | No | — | Days until this memory expires |
| `--project / -P` | text | No | — | Associate with a project (by name) |
| `--shared / -S` | boolean | No | `False` | Use shared/remote storage for this command |
| `--force / -f` | boolean | No | `False` | Store even if sensitive content detected |
| `--redact / -r` | boolean | No | `False` | Auto-redact sensitive content before storing |
| `--timestamp / --at` | text | No | — | ISO datetime of original event (e.g. '2026-03-02T08:00:00'). Defaults to now. |
| `--ephemeral` | boolean | No | `False` | Session-scoped memory: auto-expires after 24h, never synced |
| `--stdin` | boolean | No | `False` | Read content from stdin (safe for shell-special characters) |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem recall`

Query memories with intelligent routing (query type auto-detected).

```
xsnmem recall [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `query` | text | Yes | — | (positional argument) |
| `--depth / -d` | integer | No | — | Search depth (0=instant, 1=context, 2=habit, 3=deep) |
| `--limit / -l` | integer | No | — | Cap matched memories (approximate; maps to max_tokens ~200/memory) |
| `--max-tokens / -m` | integer | No | `500` | Max tokens in response |
| `--min-confidence / -c` | float | No | `0.0` | Minimum confidence threshold (0.0-1.0) |
| `--shared / -S` | boolean | No | `False` | Use shared/remote storage for this command |
| `--show-age / -a` | boolean | No | `True` | Show memory ages in results |
| `--show-routing / -R` | boolean | No | `False` | Show query routing info |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem context`

Get recent context (for injecting into AI conversations).

```
xsnmem context [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--limit / -l` | integer | No | `10` | Number of recent memories |
| `--fresh-only` | boolean | No | `False` | Only include memories < 30 days old |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem todo`

Quick shortcut to add a TODO memory.

```
xsnmem todo [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `task` | text | Yes | — | (positional argument) |
| `--priority / -p` | integer | No | `5` | Priority 0-10 (default: 5=normal, 7=high, 10=critical) |
| `--project / -P` | text | No | — | Associate with a project |
| `--expires / -e` | integer | No | — | Days until expiry (default: 30) |
| `--tag / -t` | text | No | — | Tags for the task |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem q`

Quick recall - shortcut for 'xsnmem recall'.

```
xsnmem q [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `query` | text | Yes | — | (positional argument) |
| `-d` | integer | No | — | — |

### `xsnmem a`

Quick add - shortcut for 'xsnmem remember' with auto-detect.

```
xsnmem a [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `content` | text | Yes | — | (positional argument) |
| `-p` | integer | No | — | — |

### `xsnmem last`

Show last N memories - quick view of recent activity.

```
xsnmem last [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `-n` | integer | No | `5` | Number of memories to show |

### `xsnmem today`

Show today's memories.

```
xsnmem today [OPTIONS]
```

## Brain Management {#brain}

### `xsnmem brain list`

List available brains.

```
xsnmem brain list [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem brain use`

Switch to a different brain.

```
xsnmem brain use [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | Yes | — | (positional argument) |

### `xsnmem brain create`

Create a new brain.

```
xsnmem brain create [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | Yes | — | (positional argument) |
| `--use / -u` | boolean | No | `True` | Switch to the new brain after creating |

### `xsnmem brain export`

Export brain to JSON or markdown file.

```
xsnmem brain export [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--output / -o` | text | No | — | Output file path |
| `--name / -n` | text | No | — | Brain name (default: current) |
| `--exclude-sensitive / -s` | boolean | No | `False` | Exclude memories with sensitive content |
| `--format / -f` | text | No | `json` | Export format: json or markdown |

### `xsnmem brain import`

Import brain from JSON file.

```
xsnmem brain import [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `file` | text | Yes | — | (positional argument) |
| `--name / -n` | text | No | — | Name for imported brain |
| `--use / -u` | boolean | No | `True` | Switch to imported brain |
| `--scan` | boolean | No | `True` | Scan for sensitive content before importing |

### `xsnmem brain delete`

Delete a brain.

```
xsnmem brain delete [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | Yes | — | (positional argument) |
| `--force / -f` | boolean | No | `False` | Skip confirmation |

### `xsnmem brain health`

Check brain health (freshness, sensitive content).

```
xsnmem brain health [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--name / -n` | text | No | — | Brain name (default: current) |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem brain transplant`

Transplant memories from another brain into the current brain.

```
xsnmem brain transplant [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `source` | text | Yes | — | (positional argument) |
| `--tag / -t` | text | No | — | Filter by tags |
| `--type` | text | No | — | Filter by memory types |
| `--strategy / -s` | text | No | `prefer_local` | Conflict resolution strategy |
| `--json / -j` | boolean | No | `False` | Output as JSON |

## Information & Diagnostics {#info}

### `xsnmem stats`

Show brain statistics including freshness and memory type analysis.

```
xsnmem stats [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem status`

Show current brain status, recent activity, and actionable suggestions.

```
xsnmem status [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem health`

Show brain health diagnostics with purity score and recommendations.

```
xsnmem health [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem check`

Check content for sensitive information without storing.

```
xsnmem check [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `content` | text | Yes | — | (positional argument) |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem doctor`

Run system health diagnostics.

```
xsnmem doctor [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--json / -j` | boolean | No | `False` | Output as JSON |
| `--fix` | boolean | No | `False` | Auto-fix available issues |
| `--dev` | boolean | No | `False` | Include source checkout and contributor tooling checks |

### `xsnmem dashboard`

Show a rich dashboard with brain stats and recent activity.

```
xsnmem dashboard [OPTIONS]
```

### `xsnmem ui`

Interactive memory browser with rich formatting.

```
xsnmem ui [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--type / -t` | text | No | — | Filter by memory type |
| `--search / -s` | text | No | — | Search in memory content |
| `--limit / -n` | integer | No | `20` | Number of memories to show |

### `xsnmem graph`

Visualize neural connections as a tree graph.

```
xsnmem graph [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `query` | text | No | — | (positional argument) |
| `--depth / -d` | integer | No | `2` | Traversal depth (1-3) |
| `--export / -e` | text | No | — | Export format: svg |
| `--output / -o` | text | No | — | Output file path (used with --export) |

## Training & Import/Export {#training}

### `xsnmem train`

Train a brain from documentation files (markdown).

```
xsnmem train [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `path` | text | No | `.` | (positional argument) |
| `--domain / -d` | text | No | `` | Domain tag (e.g., react, kubernetes) |
| `--brain / -b` | text | No | `` | Target brain name (default: current) |
| `--ext / -e` | text | No | — | File extensions (default: .md) |
| `--no-consolidate` | boolean | No | `False` | Skip ENRICH consolidation |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem index`

Index a codebase into neural memory for code-aware recall.

```
xsnmem index [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `path` | text | No | `.` | (positional argument) |
| `--ext / -e` | text | No | — | File extensions to index (e.g. .py) |
| `--status / -s` | boolean | No | `False` | Show indexing status instead of scanning |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem import`

Import brain from JSON file.

```
xsnmem import [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `input_file` | text | Yes | — | (positional argument) |
| `--brain / -b` | text | No | — | Target brain name (default: from file) |
| `--merge / -m` | boolean | No | `False` | Merge with existing brain |
| `--strategy` | text | No | `prefer_local` | Conflict resolution: prefer_local, prefer_remote, prefer_recent, prefer_stronger |

### `xsnmem export`

Export brain to JSON file for backup or sharing.

```
xsnmem export [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `output` | text | Yes | — | (positional argument) |
| `--brain / -b` | text | No | — | Brain to export (default: current) |

## Configuration & Setup {#config}

### `xsnmem init`

Set up XsNeuralMemory in one command.

```
xsnmem init [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--force / -f` | boolean | No | `False` | Overwrite existing config |
| `--skip-mcp` | boolean | No | `False` | Skip MCP auto-configuration |
| `--skip-skills` | boolean | No | `False` | Skip skills installation |
| `--wizard / -w` | boolean | No | `False` | Interactive setup wizard |
| `--defaults` | boolean | No | `False` | Non-interactive with all defaults |
| `--full` | boolean | No | `False` | Extended setup: embeddings, dedup, maintenance script |
| `--embeddings` | boolean | No | `False` | Set up embedding provider |
| `--skip-embeddings` | boolean | No | `False` | Skip embedding provider setup |
| `--dedup` | boolean | No | `False` | Enable dedup |

### `xsnmem setup`

Set up optional components.

```
xsnmem setup [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `component` | text | No | `` | (positional argument) |
| `--ide` | text | No | `` | Target IDE for rules: cursor, windsurf, cline, gemini, agents |
| `--all` | boolean | No | `False` | Generate rules for all supported IDEs |
| `--force / -f` | boolean | No | `False` | Overwrite existing files |

### `xsnmem mcp-config`

Generate MCP server configuration for Claude Code/Cursor.

```
xsnmem mcp-config [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--with-prompt / -p` | boolean | No | `False` | Include system prompt in config |
| `--compact / -c` | boolean | No | `False` | Use compact prompt (if --with-prompt) |

### `xsnmem prompt`

Show system prompt for AI tools.

```
xsnmem prompt [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--compact / -c` | boolean | No | `False` | Show compact version |
| `--copy` | boolean | No | `False` | Copy to clipboard (requires pyperclip) |

### `xsnmem hooks`

Install or manage git hooks for automatic memory capture.

```
xsnmem hooks [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `action` | text | No | `install` | (positional argument) |
| `--path / -p` | text | No | — | Path to git repo (default: current dir) |

### `xsnmem config preset`

Apply a configuration preset or list available presets.

```
xsnmem config preset [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | No | `` | (positional argument) |
| `--list / -l` | boolean | No | `False` | List available presets |
| `--dry-run / -n` | boolean | No | `False` | Show changes without applying |

### `xsnmem config tier`

Get or set the MCP tool tier to control token usage.

```
xsnmem config tier [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | No | `` | (positional argument) |
| `--show / -s` | boolean | No | `False` | Show current tier |

### `xsnmem install-skills`

Install XsNeuralMemory skills to ~/.claude/skills/.

```
xsnmem install-skills [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--force / -f` | boolean | No | `False` | Overwrite existing skills with latest version |
| `--list / -l` | boolean | No | `False` | List available skills without installing |

## Server & MCP {#server}

### `xsnmem serve`

Run the XsNeuralMemory API server.

```
xsnmem serve [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--host / -h` | text | No | `127.0.0.1` | Host to bind to |
| `--port / -p` | integer | No | `8000` | Port to bind to |
| `--reload / -r` | boolean | No | `False` | Enable auto-reload for development |

### `xsnmem mcp`

Run the MCP (Model Context Protocol) server.

```
xsnmem mcp [OPTIONS]
```

## Maintenance {#maintenance}

### `xsnmem decay`

Apply memory decay to simulate forgetting.

```
xsnmem decay [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--brain / -b` | text | No | — | Brain to apply decay to |
| `--dry-run / -n` | boolean | No | `False` | Preview changes without applying |
| `--prune / -p` | float | No | `0.01` | Prune below this activation level |

### `xsnmem consolidate`

Consolidate brain memories by pruning, merging, or summarizing.

```
xsnmem consolidate [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `strategy_positional` | text | No | — | (positional argument) |
| `--brain / -b` | text | No | — | Brain to consolidate |
| `--strategy / -s` | text | No | `all` | Consolidation strategy. Valid values: prune, merge, summarize, mature, infer, enrich, dream, learn_habits, dedup, sem... |
| `--dry-run / -n` | boolean | No | `False` | Preview changes without applying |
| `--prune-threshold` | float | No | `0.05` | Weight threshold for pruning synapses |
| `--merge-overlap` | float | No | `0.5` | Jaccard overlap threshold for merging fibers |
| `--min-inactive-days` | float | No | `7.0` | Minimum inactive days before pruning |

### `xsnmem cleanup`

Clean up expired or old memories.

```
xsnmem cleanup [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--expired / -e` | boolean | No | `True` | Only clean up expired memories |
| `--type / -T` | text | No | — | Only clean up specific memory type |
| `--dry-run / -n` | boolean | No | `False` | Show what would be deleted without deleting |
| `--force / -f` | boolean | No | `False` | Skip confirmation |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem flush`

Emergency flush: capture memories before context is lost.

```
xsnmem flush [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--transcript / -t` | text | No | — | Path to JSONL transcript file |
| `text` | text | No | — | (positional argument) |
| `--json / -j` | boolean | No | `False` | Output as JSON |

## Project Management {#project}

### `xsnmem project create`

Create a new project for organizing memories.

```
xsnmem project create [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | Yes | — | (positional argument) |
| `--description / -d` | text | No | — | Project description |
| `--duration / -D` | integer | No | — | Duration in days (creates end date) |
| `--tag / -t` | text | No | — | Project tags |
| `--priority / -p` | float | No | `1.0` | Project priority (default: 1.0) |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem project list`

List all projects.

```
xsnmem project list [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--active / -a` | boolean | No | `False` | Show only active projects |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem project show`

Show project details and its memories.

```
xsnmem project show [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | Yes | — | (positional argument) |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem project delete`

Delete a project (memories are preserved but unlinked).

```
xsnmem project delete [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | Yes | — | (positional argument) |
| `--force / -f` | boolean | No | `False` | Skip confirmation |

### `xsnmem project extend`

Extend a project's deadline.

```
xsnmem project extend [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | Yes | — | (positional argument) |
| `days` | integer | Yes | — | (positional argument) |
| `--json / -j` | boolean | No | `False` | Output as JSON |

## Advanced Features {#advanced}

### `xsnmem shared enable`

Enable shared mode to connect to a remote XsNeuralMemory server.

```
xsnmem shared enable [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `server_url` | text | Yes | — | (positional argument) |
| `--api-key / -k` | text | No | — | API key for authentication |
| `--timeout / -t` | float | No | `30.0` | Request timeout in seconds |

### `xsnmem shared disable`

Disable shared mode and use local storage.

```
xsnmem shared disable [OPTIONS]
```

### `xsnmem shared status`

Show shared mode status and configuration.

```
xsnmem shared status [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem shared test`

Test connection to the shared server.

```
xsnmem shared test [OPTIONS]
```

### `xsnmem shared sync`

Manually sync local brain with remote server.

```
xsnmem shared sync [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--direction / -d` | text | No | `both` | Sync direction: push, pull, or both |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem habits list`

List learned workflow habits.

```
xsnmem habits list [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem habits show`

Show details of a specific learned habit.

```
xsnmem habits show [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | Yes | — | (positional argument) |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem habits clear`

Clear all learned habits.

```
xsnmem habits clear [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--force / -f` | boolean | No | `False` | Skip confirmation |

### `xsnmem habits status`

Show progress toward habit detection.

```
xsnmem habits status [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem version create`

Create a version snapshot of the current brain state.

```
xsnmem version create [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `name` | text | Yes | — | (positional argument) |
| `--description / -d` | text | No | `` | Description |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem version list`

List brain versions.

```
xsnmem version list [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--limit / -l` | integer | No | `20` | Max versions |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem version rollback`

Rollback brain to a previous version.

```
xsnmem version rollback [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `version_id` | text | Yes | — | (positional argument) |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem version diff`

Compare two brain versions.

```
xsnmem version diff [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `from_version` | text | Yes | — | (positional argument) |
| `to_version` | text | Yes | — | (positional argument) |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem telegram status`

Show Telegram integration status.

```
xsnmem telegram status [OPTIONS]
```

### `xsnmem telegram test`

Send a test message to verify configuration.

```
xsnmem telegram test [OPTIONS]
```

### `xsnmem telegram backup`

Send brain database file as backup to Telegram.

```
xsnmem telegram backup [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--brain / -b` | text | No | — | Brain name (default: active brain) |

### `xsnmem list`

List memories with filtering by type, priority, project, and status.

```
xsnmem list [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--type / -T` | text | No | — | Filter by memory type (fact, decision, todo, etc.) |
| `--min-priority / -p` | integer | No | — | Minimum priority (0-10) |
| `--project / -P` | text | No | — | Filter by project name |
| `--expired / -e` | boolean | No | `False` | Show only expired memories |
| `--include-expired` | boolean | No | `False` | Include expired memories in results |
| `--limit / -l` | integer | No | `20` | Maximum number of results |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem migrate`

Migrate brain data between storage backends.

```
xsnmem migrate [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `target` | text | Yes | — | (positional argument) |
| `--brain / -b` | text | No | — | Specific brain to migrate (default: current) |
| `--pg-host` | text | No | `localhost` | PostgreSQL host |
| `--pg-port` | integer | No | `5432` | PostgreSQL port |
| `--pg-database` | text | No | `xsneuralmemory` | PostgreSQL database name |
| `--pg-user` | text | No | `postgres` | PostgreSQL user |
| `--pg-password` | text | No | `` | PostgreSQL password (or use NEURAL_MEMORY_POSTGRES_PASSWORD env) |

### `xsnmem update`

Update xsneural-memory to the latest version.

```
xsnmem update [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--force / -f` | boolean | No | `False` | Force update even if already latest |
| `--check / -c` | boolean | No | `False` | Only check for updates, don't install |

## Other {#other}

### `xsnmem edit`

Edit a memory's type, content, priority, or tier.

```
xsnmem edit [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `memory_id` | text | Yes | — | (positional argument) |
| `--type / -T` | text | No | — | New memory type |
| `--content / -c` | text | No | — | New content for the anchor neuron |
| `--priority / -p` | integer | No | — | New priority 0-10 |
| `--tier` | text | No | — | New tier: hot, warm, or cold |
| `--shared / -S` | boolean | No | `False` | Use shared/remote storage |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem forget`

Soft- or hard-delete a memory by fiber ID (or neuron ID with --hard).

```
xsnmem forget [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `memory_id` | text | Yes | — | (positional argument) |
| `--hard` | boolean | No | `False` | Permanent deletion (cascade cleanup). Default is soft delete (expire now). |
| `--reason / -r` | text | No | `` | Reason for forgetting (logged for audit) |
| `--shared / -S` | boolean | No | `False` | Use shared/remote storage |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem lifecycle`

Manage memory lifecycle states.

```
xsnmem lifecycle [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `action` | text | No | `status` | (positional argument) |
| `neuron_id` | text | No | — | (positional argument) |
| `--brain / -b` | text | No | — | Brain name |

### `xsnmem pin`

Pin a fiber as permanent KB (skips decay/prune; promotes tier to HOT).

```
xsnmem pin [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `fiber_id` | text | Yes | — | (positional argument) |
| `--shared / -S` | boolean | No | `False` | Use shared/remote storage |
| `--limit / -l` | integer | No | `50` | When fiber_id='list', cap number of results |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem shared activate`

Activate a XsNeuralMemory Pro license key.

```
xsnmem shared activate [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--key / -k` | text | Yes | — | License key (NM-PRO-XXXX-XXXX-XXXX) |

### `xsnmem show`

Show full content + metadata for a memory by ID.

```
xsnmem show [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `memory_id` | text | Yes | — | (positional argument) |
| `--shared / -S` | boolean | No | `False` | Use shared/remote storage |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem storage status`

Show current storage backend status.

```
xsnmem storage status [OPTIONS]
```

### `xsnmem storage switch`

Switch active storage backend.

```
xsnmem storage switch [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `backend` | text | Yes | — | (positional argument) |

### `xsnmem sync activate`

Activate a XsNeuralMemory Pro license key.

```
xsnmem sync activate [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--key / -k` | text | Yes | — | License key (NM-PRO-XXXX-XXXX-XXXX) |

### `xsnmem sync disable`

Disable shared mode and use local storage.

```
xsnmem sync disable [OPTIONS]
```

### `xsnmem sync enable`

Enable shared mode to connect to a remote XsNeuralMemory server.

```
xsnmem sync enable [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `server_url` | text | Yes | — | (positional argument) |
| `--api-key / -k` | text | No | — | API key for authentication |
| `--timeout / -t` | float | No | `30.0` | Request timeout in seconds |

### `xsnmem sync status`

Show shared mode status and configuration.

```
xsnmem sync status [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem sync sync`

Manually sync local brain with remote server.

```
xsnmem sync sync [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--direction / -d` | text | No | `both` | Sync direction: push, pull, or both |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem sync test`

Test connection to the shared server.

```
xsnmem sync test [OPTIONS]
```

### `xsnmem unpin`

Unpin a fiber (removes grounding; allows decay/prune again).

```
xsnmem unpin [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `fiber_id` | text | Yes | — | (positional argument) |
| `--shared / -S` | boolean | No | `False` | Use shared/remote storage |
| `--json / -j` | boolean | No | `False` | Output as JSON |

### `xsnmem watch`

Watch a directory and auto-ingest files into memory.

```
xsnmem watch [OPTIONS]
```

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `directory` | text | No | `` | (positional argument) |
| `--action / -a` | text | No | `scan` | Action: scan, start, stop, status |
| `--json / -j` | boolean | No | `False` | Output as JSON |

---

*Auto-generated by `scripts/gen_cli_docs.py` from Typer app introspection — 82 commands.*
