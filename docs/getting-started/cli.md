# CLI Guide

Guide to using the XsNeuralMemory CLI with examples and common workflows.

!!! info "See also"
    For a complete auto-generated reference of all 66 commands, see the [CLI Reference](cli-reference.md).
    For MCP tool usage in Claude Code, see the [MCP Tools Reference](../api/mcp-tools.md).

## Core Commands

### xsnmem remember

Store a memory in the brain.

```bash
xsnmem remember "content" [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--tag` | `-t` | Tags for the memory (repeatable) |
| `--type` | `-T` | Memory type (auto-detected if not specified) |
| `--priority` | `-p` | Priority 0-10 (0=lowest, 5=normal, 10=critical) |
| `--expires` | `-e` | Days until expiry |
| `--project` | `-P` | Associate with project |
| `--shared` | `-S` | Use shared/remote storage |
| `--force` | `-f` | Store even if sensitive content detected |
| `--redact` | `-r` | Auto-redact sensitive content |
| `--json` | `-j` | Output as JSON |

**Examples:**

```bash
xsnmem remember "Fixed auth bug with null check"
xsnmem remember "We decided to use PostgreSQL" --type decision
xsnmem remember "Refactor auth module" --type todo --priority 7
xsnmem remember "Meeting notes" --expires 7 --tag meeting
xsnmem remember "Team knowledge" --shared
```

### xsnmem recall

Query memories using spreading activation.

```bash
xsnmem recall "query" [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--depth` | `-d` | Search depth (0=instant, 1=context, 2=habit, 3=deep) |
| `--max-tokens` | `-m` | Max tokens in response (default: 500) |
| `--min-confidence` | `-c` | Minimum confidence threshold |
| `--shared` | `-S` | Use shared/remote storage |
| `--show-age` | `-a` | Show memory ages (default: true) |
| `--show-routing` | `-R` | Show query routing info |
| `--json` | `-j` | Output as JSON |

**Examples:**

```bash
xsnmem recall "auth bug fix"
xsnmem recall "meetings with Alice" --depth 2
xsnmem recall "Why did the build fail?" --show-routing
xsnmem recall "team decisions" --shared --min-confidence 0.5
```

### xsnmem todo

Quick shortcut for TODO items.

```bash
xsnmem todo "task" [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--priority` | `-p` | Priority 0-10 (default: 5) |
| `--project` | `-P` | Associate with project |
| `--expires` | `-e` | Days until expiry (default: 30) |
| `--tag` | `-t` | Tags (repeatable) |
| `--json` | `-j` | Output as JSON |

### xsnmem context

Get recent memories for context injection.

```bash
xsnmem context [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--limit` | `-l` | Number of recent memories (default: 10) |
| `--fresh-only` | | Only include memories < 30 days old |
| `--json` | `-j` | Output as JSON |

### xsnmem list

List memories with filters.

```bash
xsnmem list [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--type` | `-T` | Filter by memory type |
| `--min-priority` | `-p` | Minimum priority |
| `--project` | `-P` | Filter by project |
| `--expired` | `-e` | Show only expired memories |
| `--include-expired` | | Include expired in results |
| `--limit` | `-l` | Maximum results (default: 20) |
| `--json` | `-j` | Output as JSON |

### xsnmem stats

Show brain statistics.

```bash
xsnmem stats [--json]
```

### xsnmem check

Check content for sensitive information.

```bash
xsnmem check "content" [--json]
```

### xsnmem cleanup

Clean expired memories.

```bash
xsnmem cleanup [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--expired` | `-e` | Only clean expired (default: true) |
| `--type` | `-T` | Only clean specific type |
| `--dry-run` | `-n` | Preview without deleting |
| `--force` | `-f` | Skip confirmation |

### xsnmem consolidate

Consolidate brain memories: prune weak links, merge overlapping fibers,
advance episodic memories to semantic stage, and more.

```bash
xsnmem consolidate [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--brain` | `-b` | Brain to consolidate (default: current) |
| `--strategy` | `-s` | Strategy to run (default: `all`) |
| `--dry-run` | `-n` | Preview without applying changes |
| `--prune-threshold` | | Synapse weight threshold for pruning (default: 0.05) |
| `--merge-overlap` | | Jaccard overlap threshold for merging (default: 0.5) |
| `--min-inactive-days` | | Minimum inactive days before pruning (default: 7.0) |

**Valid strategies:**

| Strategy | Description |
|----------|-------------|
| `prune` | Remove weak synapses and orphaned neurons |
| `merge` | Combine overlapping fibers |
| `summarize` | Create concept neurons for topic clusters |
| `mature` | Advance episodic memories to semantic stage |
| `infer` | Add inferred synapses from co-activation patterns |
| `enrich` | Enrich neurons with extracted metadata |
| `dream` | Generate synthetic bridging memories |
| `learn_habits` | Extract recurring workflow patterns |
| `dedup` | Merge near-duplicate memories |
| `semantic_link` | Add cross-domain semantic connections |
| `compress` | Compress old low-activation fibers |
| `all` | Run all strategies in dependency order (default) |

> **Note:** `mature` is a fully supported strategy. It advances episodic memories
> to the semantic stage, which improves recall quality. `xsnmem health` may recommend
> running it when the consolidation ratio is low.

**Examples:**

```bash
xsnmem consolidate                          # Run all strategies
xsnmem consolidate --strategy prune         # Only prune weak links
xsnmem consolidate -s mature                # Advance episodic memories
xsnmem consolidate --dry-run                # Preview without changes
xsnmem consolidate -s merge --merge-overlap 0.3
```

> **Tip:** Always use `--strategy <name>` (named flag). Positional syntax
> (`xsnmem consolidate prune`) is not supported and will produce a helpful error.

### xsnmem decay

Apply memory decay (Ebbinghaus forgetting curve).

```bash
xsnmem decay [OPTIONS]
```

**Options:**

| Option | Description |
|--------|-------------|
| `--brain` | Brain name (default: current) |
| `--dry-run` | Preview without applying |
| `--prune-threshold` | Threshold for pruning (default: 0.01) |

---

## Brain Commands

### xsnmem brain list

List all brains.

```bash
xsnmem brain list [--json]
```

### xsnmem brain create

Create a new brain.

```bash
xsnmem brain create NAME [--use/--no-use]
```

### xsnmem brain use

Switch to a brain.

```bash
xsnmem brain use NAME
```

### xsnmem brain export

Export brain to file.

```bash
xsnmem brain export [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--output` | `-o` | Output file path |
| `--name` | `-n` | Brain name (default: current) |
| `--exclude-sensitive` | `-s` | Exclude sensitive content |

### xsnmem brain import

Import brain from file.

```bash
xsnmem brain import FILE [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--name` | `-n` | Name for imported brain |
| `--use` | `-u` | Switch to imported brain |
| `--merge` | | Merge with existing brain |
| `--scan` | | Scan for sensitive content |

### xsnmem brain delete

Delete a brain.

```bash
xsnmem brain delete NAME [--force]
```

### xsnmem brain health

Check brain health.

```bash
xsnmem brain health [--name NAME] [--json]
```

---

## Project Commands

### xsnmem project create

Create a project.

```bash
xsnmem project create NAME [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--description` | `-d` | Project description |
| `--duration` | `-D` | Duration in days |
| `--tag` | `-t` | Tags (repeatable) |
| `--priority` | `-p` | Priority (default: 1.0) |

### xsnmem project list

List projects.

```bash
xsnmem project list [--active] [--json]
```

### xsnmem project show

Show project details.

```bash
xsnmem project show NAME [--json]
```

### xsnmem project delete

Delete a project.

```bash
xsnmem project delete NAME [--force]
```

### xsnmem project extend

Extend project deadline.

```bash
xsnmem project extend NAME DAYS [--json]
```

---

## Shared Mode Commands

### xsnmem shared enable

Enable shared storage mode.

```bash
xsnmem shared enable URL [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--api-key` | `-k` | API key for authentication |
| `--timeout` | `-t` | Request timeout in seconds |

### xsnmem shared disable

Disable shared mode.

```bash
xsnmem shared disable
```

### xsnmem shared status

Show shared mode status.

```bash
xsnmem shared status [--json]
```

### xsnmem shared test

Test server connection.

```bash
xsnmem shared test
```

### xsnmem shared sync

Sync with server.

```bash
xsnmem shared sync [--direction push|pull|both] [--json]
```

---

## Telegram Commands

### xsnmem telegram status

Show Telegram integration configuration status.

```bash
xsnmem telegram status [--json]
```

Shows: bot token configured (yes/no), bot name/username, chat IDs, backup-on-consolidation flag.

### xsnmem telegram test

Send a test message to all configured Telegram chats.

```bash
xsnmem telegram test [--json]
```

Verifies bot token and chat IDs are working. Sends a "XsNeuralMemory test" message.

### xsnmem telegram backup

Send brain .db file as backup to all configured Telegram chats.

```bash
xsnmem telegram backup [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--brain` | `-b` | Brain name (default: current) |
| `--json` | `-j` | Output as JSON |

**Setup:**

1. Set bot token: `export NMEM_TELEGRAM_BOT_TOKEN="your-bot-token"`
2. Add chat IDs to `~/.xsneuralmemory/config.toml`:

```toml
[telegram]
enabled = true
chat_ids = ["123456789"]
```

**Examples:**

```bash
xsnmem telegram status               # Check config
xsnmem telegram test                  # Verify bot works
xsnmem telegram backup                # Backup current brain
xsnmem telegram backup --brain work   # Backup specific brain
```

---

## Server Commands

### xsnmem serve

Start the FastAPI server.

```bash
xsnmem serve [OPTIONS]
```

**Options:**

| Option | Description |
|--------|-------------|
| `--host` | Host to bind (default: 127.0.0.1) |
| `--port` | Port to bind (default: 8000) |
| `--reload` | Enable auto-reload for development |

### xsnmem mcp

Start MCP server for Claude integration.

```bash
xsnmem mcp
```

### xsnmem prompt

Show MCP system prompt.

```bash
xsnmem prompt [--compact] [--json]
```

### xsnmem mcp-config

Show MCP configuration.

```bash
xsnmem mcp-config
```

### xsnmem install-skills

Install bundled agent skills to `~/.claude/skills/`.

```bash
xsnmem install-skills [OPTIONS]
```

**Options:**

| Option | Short | Description |
|--------|-------|-------------|
| `--force` | `-f` | Overwrite existing skills with latest version |
| `--list` | `-l` | List available skills without installing |

**Examples:**

```bash
xsnmem install-skills            # Install all skills
xsnmem install-skills --force    # Overwrite with latest
xsnmem install-skills --list     # Show available skills
```

---

## Memory Types

| Type | Description | Default Expiry |
|------|-------------|----------------|
| `fact` | Objective information | Never |
| `decision` | Choices made | Never |
| `preference` | User preferences | Never |
| `todo` | Action items | 30 days |
| `insight` | Learned patterns | Never |
| `context` | Situational info | 7 days |
| `instruction` | User guidelines | Never |
| `error` | Error patterns | Never |
| `workflow` | Process patterns | Never |
| `reference` | External references | Never |

## Depth Levels

| Level | Name | Description |
|-------|------|-------------|
| 0 | Instant | Direct recall (who, what, where) |
| 1 | Context | Before/after context (2-3 hops) |
| 2 | Habit | Cross-time patterns |
| 3 | Deep | Full causal/emotional analysis |
