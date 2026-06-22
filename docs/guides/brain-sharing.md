# Brain Sharing

Share knowledge between agents and team members.

## Overview

XsNeuralMemory supports multiple ways to share brains:

| Mode | Description | Use Case |
|------|-------------|----------|
| **Export/Import** | File-based transfer | Backup, offline sharing |
| **Shared Server** | Real-time HTTP sync | Team collaboration |
| **Fork** | Create copy of brain | Start from template |
| **Merge** | Combine two brains | Aggregate knowledge |

## Export & Import

### Export a Brain

```bash
# Export current brain
xsnmem brain export -o backup.json

# Export specific brain
xsnmem brain export --name work -o work-backup.json

# Export without sensitive content
xsnmem brain export --exclude-sensitive -o safe-share.json
```

### Import a Brain

```bash
# Import as new brain
xsnmem brain import backup.json

# Import with custom name
xsnmem brain import backup.json --name imported-brain

# Import and switch to it
xsnmem brain import backup.json --use

# Merge into existing brain
xsnmem brain import additional.json --merge

# Scan for sensitive content first
xsnmem brain import untrusted.json --scan
```

### Export Format

The export is a JSON file containing:

```json
{
  "brain_id": "brain-123",
  "exported_at": "2026-02-05T10:00:00Z",
  "version": "0.4.0",
  "neurons": [...],
  "synapses": [...],
  "fibers": [...],
  "typed_memories": [...],
  "neuron_states": [...],
  "metadata": {
    "neuron_count": 150,
    "synapse_count": 280,
    "fiber_count": 45
  }
}
```

## Shared Server Mode

### Enable Shared Mode

Connect to a XsNeuralMemory server:

```bash
# Enable with server URL
xsnmem shared enable http://localhost:8000

# With API key authentication
xsnmem shared enable https://memory.example.com --api-key YOUR_KEY

# With custom timeout
xsnmem shared enable http://localhost:8000 --timeout 60
```

### Check Status

```bash
xsnmem shared status
```

Output:
```
Shared mode: ENABLED
Server: http://localhost:8000
Connection: OK
Last sync: 2 minutes ago
```

### Test Connection

```bash
xsnmem shared test
```

### Use Shared Storage

Once enabled, commands automatically use remote storage:

```bash
# Store to remote
xsnmem remember "Shared team knowledge"

# Query from remote
xsnmem recall "team decisions"
```

### Per-Command Sharing

Use `--shared` flag for single commands without enabling globally:

```bash
xsnmem remember "Team insight" --shared
xsnmem recall "project status" --shared
```

### Sync Local with Remote

```bash
# Full bidirectional sync
xsnmem shared sync

# Push local to server only
xsnmem shared sync --direction push

# Pull from server only
xsnmem shared sync --direction pull
```

### Disable Shared Mode

```bash
xsnmem shared disable
```

## Running a Server

### Start Server

```bash
pip install xsneural-memory[server]
xsnmem serve --host 0.0.0.0 --port 8000
```

### Server Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/memory/encode` | POST | Store memory |
| `/memory/query` | POST | Query memories |
| `/brain/create` | POST | Create brain |
| `/brain/{id}` | GET | Get brain info |
| `/brain/{id}/export` | GET | Export brain |
| `/sync/ws` | WS | Real-time sync |
| `/ui` | GET | Web visualization |
| `/api/graph` | GET | Graph data for UI |

### Docker Deployment

```dockerfile
FROM python:3.11-slim

RUN pip install xsneural-memory[server]

EXPOSE 8000

CMD ["uvicorn", "xsneural_memory.server:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t xsneural-memory-server .
docker run -p 8000:8000 xsneural-memory-server
```

## Use Cases

### Team Knowledge Base

1. One team member runs the server
2. All team members connect with `xsnmem shared enable`
3. Decisions, patterns, and errors are automatically shared

```bash
# Team member 1
xsnmem remember "API rate limit is 1000/hour" --type fact --shared

# Team member 2 (sees the same knowledge)
xsnmem recall "rate limit" --shared
```

### Brain Templates

Create template brains for common setups:

```bash
# Create template
xsnmem brain create python-project-template
xsnmem remember "Use black for formatting" --type instruction
xsnmem remember "Run pytest before commit" --type workflow
xsnmem brain export -o python-template.json

# Share with team
# Each person imports as starting point
xsnmem brain import python-template.json --name my-project
```

### Knowledge Transfer

When onboarding or handing off:

```bash
# Expert exports their brain
xsnmem brain export --name auth-expertise -o auth-brain.json

# New team member imports
xsnmem brain import auth-brain.json --name auth-learning
xsnmem recall "authentication best practices"
```

### Multi-Agent Collaboration

Multiple AI agents share knowledge:

```bash
# Agent 1 learns something
xsnmem remember "User prefers detailed explanations" --type preference --shared

# Agent 2 uses that knowledge
xsnmem recall "user preferences" --shared
```

## Security Considerations

### Before Sharing

!!! warning "Check for Sensitive Content"
    Always check brain health before sharing:
    ```bash
    xsnmem brain health
    ```

### Safe Export

```bash
# Exclude sensitive content
xsnmem brain export --exclude-sensitive -o safe.json

# Scan import for issues
xsnmem brain import untrusted.json --scan
```

### Brain Isolation

Use separate brains for different security levels:

```bash
xsnmem brain create public-knowledge    # Safe to share
xsnmem brain create internal-only       # Team only
xsnmem brain create personal            # Never share
```

### Server Security

For production deployments:

- Use HTTPS
- Implement authentication (API keys)
- Set up proper CORS
- Use rate limiting
- Monitor for abuse

## Merge Strategies

When importing with `--merge`:

| Strategy | Behavior |
|----------|----------|
| Keep newer | Conflicting memories keep newer timestamp |
| Keep both | Both versions preserved with tags |
| Ask | Prompt for each conflict |

```bash
# Merge with existing brain
xsnmem brain import updates.json --merge
```

## Troubleshooting

### Connection Failed

```bash
# Check server is running
curl http://localhost:8000/health

# Check firewall/network
ping memory.example.com

# Increase timeout
xsnmem shared enable http://slow-server.com --timeout 120
```

### Sync Conflicts

```bash
# Check current status
xsnmem shared status

# Force push local
xsnmem shared sync --direction push

# Force pull remote
xsnmem shared sync --direction pull
```

### Large Exports

For very large brains:

```bash
# Export with compression
xsnmem brain export -o brain.json
gzip brain.json

# Import compressed
gunzip brain.json.gz
xsnmem brain import brain.json
```
