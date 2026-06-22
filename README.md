# XsNeuralMemory

[![GitHub stars](https://img.shields.io/github/stars/Ngocrongvat/xsneural-memory?style=social)](https://github.com/Ngocrongvat/xsneural-memory/stargazers)
[![PyPI](https://img.shields.io/pypi/v/xsneural-memory.svg)](https://pypi.org/project/xsneural-memory/)
[![Downloads](https://img.shields.io/pypi/dm/xsneural-memory)](https://pypi.org/project/xsneural-memory/)
[![CI](https://github.com/Ngocrongvat/xsneural-memory/workflows/CI/badge.svg)](https://github.com/Ngocrongvat/xsneural-memory/actions)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![VS Code](https://img.shields.io/visual-studio-marketplace/v/neuralmem.xsneuralmemory?label=VS%20Code)](https://marketplace.visualstudio.com/items?itemName=neuralmem.xsneuralmemory)
[![OpenClaw Plugin](https://img.shields.io/npm/v/xsneuralmemory?label=OpenClaw)](https://www.npmjs.com/package/xsneuralmemory)

**Your AI agent forgets everything between sessions. XsNeural Memory gives it a brain.**

<p align="center">
  <img src="docs/assets/images/hero-brain.svg" alt="XsNeural Memory — spreading activation" width="720"/>
</p>

Memories are stored as interconnected neurons and recalled through spreading activation — the same way the human brain works. No vector database. No API calls. No monthly embedding bill.

```bash
pip install xsneural-memory
```

Restart your AI tool. Your agent now remembers — no `init` needed, the MCP server auto-initializes on first use.

---

## 3 Tools. That's It.

63 MCP tools are available, but you only need three:

| Tool | What it does |
|------|-------------|
| `nmem_remember` | Store a memory — auto-detects type, tags, and connections |
| `nmem_recall` | Recall through spreading activation — related memories surface naturally |
| `nmem_health` | Brain health score (A–F) with actionable fix suggestions |

Everything else — sessions, context loading, habit tracking, maintenance — works transparently in the background.

> [All 63 MCP tools →](https://ngocrongvat.github.io/xsneural-memory/api/mcp-tools/)

---

## What Makes This Different

Most memory tools are search engines. XsNeural Memory is a **graph that thinks**.

When you ask "Why did Tuesday's outage happen?", a vector database returns the most similar sentence. XsNeural Memory traces the chain:

```
outage ← CAUSED_BY ← JWT expiry ← SUGGESTED_BY ← Alice's review
```

**Relationships are explicit** — `CAUSED_BY`, `LEADS_TO`, `RESOLVED_BY`, `CONTRADICTS` — so your agent doesn't just find memories, it *reasons* through them.

| | Search-based (RAG) | XsNeural Memory |
|--|---------------------|---------------|
| Retrieval | Similarity score | Graph traversal |
| Relationships | None | 24 explicit types |
| LLM required | Yes (embedding) | No — fully offline |
| Multi-hop reasoning | Multiple queries | One traversal |
| Memory lifecycle | Static | Decay, reinforcement, consolidation |
| Cost per 1K queries | ~$0.02 | **$0.00** |

---

## Cloud Sync — Your Data, Your Infrastructure

Sync your brain across every machine. Unlike other memory tools, **we never store your data**.

```
Laptop ←→ Your Cloudflare Worker ←→ Desktop
                  ↕
              Your Phone
```

You deploy the sync hub to **your own Cloudflare account** (free tier). Your D1 database, your encryption key, your data. We provide the code — you own the infrastructure.

```bash
xsnmem sync              # push/pull changes
xsnmem sync --auto       # auto-sync after every remember/recall
```

Sync uses **Merkle delta** — only diffs travel, not the full brain. Fast, efficient, private.

> [Cloud Sync setup guide →](https://ngocrongvat.github.io/xsneural-memory/guides/cloud-sync/)

---

## Features

#### Memory & Recall
- **14 memory types** — fact, decision, error, insight, preference, workflow, instruction, and more
- **Spreading activation** — memories surface by association, not keyword match
- **Cognitive reasoning** — hypothesize, submit evidence, make predictions, verify with Bayesian confidence
- **Workload presets** — `xsnmem config preset {balanced,safe-cost,max-recall,chat-heavy}` tune the brain for SaaS, frugal mode, deep retention, or conversational agents
- **Temporal recall** — `nmem_causal` exposes `temporal_range` and `temporal_neighborhood` actions; see the [Temporal Recall Recipes guide](https://ngocrongvat.github.io/xsneural-memory/guides/temporal-recipes/)

#### Knowledge Ingestion
- **Train from documents** — PDF, DOCX, PPTX, HTML, JSON, XLSX, CSV ingested into permanent brain knowledge
- **Import adapters** — migrate from ChromaDB, Mem0, Cognee, Graphiti, LlamaIndex in one command

#### Lifecycle & Storage
- **Memory consolidation** — episodic memories mature into semantic knowledge over time
- **Compression tiers** — full → summary → essence → ghost → metadata (reclaim storage, keep meaning)
- **Brain versioning** — snapshot, rollback, diff, transplant memories between brains

#### Community
- **Brain Store** — browse, import, and publish pre-built brains to the community marketplace
- **3 seed brains** — Python Best Practices, Git Workflows, Docker Essentials (ready to import)

#### Ecosystem
- **Web dashboard** — 7-page React UI with graph visualization, health radar, timeline, mindmap, Brain Store
- **VS Code extension** — memory tree, graph explorer, CodeLens, WebSocket sync ([Marketplace →](https://marketplace.visualstudio.com/items?itemName=neuralmem.xsneuralmemory))
- **Safety** — Fernet encryption, sensitive content auto-detection, parameterized SQL, path validation
- **Telegram backup** — send brain `.db` files to Telegram for offsite backup

---

## Quick Examples

```bash
# Store memories (type auto-detected)
xsnmem remember "Fixed auth bug with null check in login.py:42"
xsnmem remember "We decided to use PostgreSQL" --type decision
xsnmem todo "Review PR #123" --priority 7

# Recall
xsnmem recall "auth bug"
xsnmem recall "database decision" --depth 2

# Brain management
xsnmem brain list && xsnmem brain health
xsnmem brain export -o backup.json

# Sync across devices
xsnmem sync --full

# Web dashboard
xsnmem serve    # http://localhost:8000/dashboard
```

```python
import asyncio
from xsneural_memory import Brain
from xsneural_memory.storage import InMemoryStorage
from xsneural_memory.engine.encoder import MemoryEncoder
from xsneural_memory.engine.retrieval import ReflexPipeline

async def main():
    storage = InMemoryStorage()
    brain = Brain.create("my_brain")
    await storage.save_brain(brain)
    storage.set_brain(brain.id)

    encoder = MemoryEncoder(storage, brain.config)
    await encoder.encode("Met Alice to discuss API design")
    await encoder.encode("Decided to use FastAPI for backend")

    pipeline = ReflexPipeline(storage, brain.config)
    result = await pipeline.query("What did we decide about backend?")
    print(result.context)  # "Decided to use FastAPI for backend"

asyncio.run(main())
```

---

## XsNeural Memory Pro

Free XsNeural Memory is complete — 63 tools, unlimited memories, fully offline. **You never have to pay.**

But past 10K memories, things change. Keyword matching misses semantically related content. Consolidation slows to minutes. Storage grows unbounded. If your agent's brain is getting big, Pro makes it smart.

### Free recalls by keyword. Pro recalls by meaning.

```
Query: "authentication improvements"

Free (FTS5):  2 results — exact matches only
Pro  (HNSW):  7 results — includes "JWT rotation", "session hardening", "OAuth migration"
```

### What Pro adds

| | Free (SQLite) | Pro (InfinityDB) |
|--|:---:|:---:|
| **Recall** | Keyword match (FTS5) | Semantic similarity (HNSW) |
| **Speed at 1M neurons** | ~500ms | **<5ms** |
| **Scale tested** | ~50K neurons | 2M+ neurons |
| **Compression** | Text-level trimming | 5-tier vector compression (97% savings) |
| **Consolidation** | O(N²) brute-force | O(N×k) HNSW clustering |
| **Storage per 1M** | ~5 GB | **~1 GB** |
| **Cloud sync** | Manual push/pull | Merkle delta (auto, diffs only) |

### Pro-exclusive features

- **Cone Queries** — adjustable semantic recall. Narrow the cone for precision, widen for exploration
- **Smart Merge** — consolidation that scales to 1M+ neurons using HNSW neighbor clustering
- **Directional Compression** — compress along multiple semantic axes while preserving meaning
- **5-Tier Auto Lifecycle** — memories flow from float32 → float16 → int8 → binary → metadata. Auto-promote on access

### Get Pro

```bash
pip install xsneural-memory                 # Pro features included
xsnmem pro activate YOUR_LICENSE_KEY       # activate license
xsnmem pro status                          # verify: Pro: Active
```

**[$9/mo](https://ngocrongvat.github.io/xsneural-memory/landing/pricing/)** — 30-day money-back guarantee. All free tools keep working. Downgrade anytime, keep your data.

> [Pro quickstart →](https://ngocrongvat.github.io/xsneural-memory/guides/pro-quickstart/) · [Full comparison →](https://ngocrongvat.github.io/xsneural-memory/landing/pro/) · [Pricing →](https://ngocrongvat.github.io/xsneural-memory/landing/pricing/)

---

## Setup by Tool

<details>
<summary><b>Claude Code (Plugin)</b></summary>

```bash
/plugin marketplace add Ngocrongvat/xsneural-memory
/plugin install xsneural-memory@xsneural-memory-marketplace
```

</details>

<details>
<summary><b>Cursor / Windsurf / Other MCP Clients</b></summary>

```bash
pip install xsneural-memory
```

Add to your editor's MCP config:

```json
{
  "mcpServers": {
    "xsneural-memory": { "command": "xsnmem-mcp" }
  }
}
```

</details>

<details>
<summary><b>OpenClaw (Plugin)</b></summary>

```bash
pip install xsneural-memory && npm install -g xsneuralmemory
```

Set memory slot in `~/.openclaw/openclaw.json`:
```json
{ "plugins": { "slots": { "memory": "xsneuralmemory" } } }
```

</details>

<details>
<summary><b>Upgrade to Pro</b></summary>

Already using XsNeural Memory? Just activate your key:

```bash
xsnmem pro activate YOUR_LICENSE_KEY    # activate license
```

Then enable InfinityDB (semantic search engine):

```toml
# ~/.xsneuralmemory/config.toml
storage_backend = "infinitydb"
```

Restart your MCP server. Existing memories are auto-migrated from SQLite to InfinityDB on first startup.

> [Get a license →](https://ngocrongvat.github.io/xsneural-memory/landing/pricing/) · [Pro quickstart →](https://ngocrongvat.github.io/xsneural-memory/guides/pro-quickstart/)

</details>

<details>
<summary><b>Installation extras</b></summary>

```bash
pip install xsneural-memory[server]              # FastAPI server + dashboard
pip install xsneural-memory[extract]             # PDF/DOCX/PPTX/HTML/XLSX extraction
pip install xsneural-memory[nlp-vi]              # Vietnamese NLP
pip install xsneural-memory[embeddings]          # Local embedding models
pip install xsneural-memory[embeddings-openai]   # OpenAI embeddings
pip install xsneural-memory[all]                 # Everything
```

</details>

<details>
<summary><b>Benchmarks vs alternatives</b></summary>

| Metric | XsNeuralMemory | Mem0 | Cognee |
|--------|:---:|:---:|:---:|
| **Write 50 memories** | 1.2s | 148.2s (121x slower) | 290.6s (80x slower) |
| **Read 20 queries** | 1.8s | 2.9s | 34.6s |
| **API calls** | **0** | 70 | 149 |

Zero LLM calls, zero API cost. [Full benchmarks →](docs/benchmarks.md)

</details>

---

## Documentation

| Guide | Description |
|-------|-------------|
| [Quickstart Guide](https://ngocrongvat.github.io/xsneural-memory/guides/quickstart-guide/) | Interactive guide with animated demos |
| [Pro Quickstart](https://ngocrongvat.github.io/xsneural-memory/guides/pro-quickstart/) | Get started with Pro features |
| [CLI Reference](https://ngocrongvat.github.io/xsneural-memory/getting-started/cli-reference/) | All 66 CLI commands |
| [MCP Tools Reference](https://ngocrongvat.github.io/xsneural-memory/api/mcp-tools/) | All 63 MCP tools with parameters |
| [Cloud Sync](https://ngocrongvat.github.io/xsneural-memory/guides/cloud-sync/) | Multi-device sync setup |
| [Brain Health Guide](https://ngocrongvat.github.io/xsneural-memory/guides/brain-health/) | Understanding and improving brain health |
| [Embedding Setup](https://ngocrongvat.github.io/xsneural-memory/guides/embedding-setup/) | Configure embedding providers |
| [Architecture](https://ngocrongvat.github.io/xsneural-memory/architecture/overview/) | Technical design deep-dive |

## Development

```bash
git clone https://github.com/Ngocrongvat/xsneural-memory
cd xsneural-memory && pip install -e ".[dev]"
xsnmem doctor --dev        # Verify contributor setup
pytest tests/ -v          # 7400+ tests
ruff check src/ tests/    # Lint
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Support

If XsNeural Memory helps your AI agent remember, please consider giving it a star — it helps others discover the project and keeps development going.

<a href="https://github.com/Ngocrongvat/xsneural-memory/stargazers">
  <img src="https://img.shields.io/github/stars/Ngocrongvat/xsneural-memory?style=social" alt="Star on GitHub"/>
</a>

You can also [sponsor](https://github.com/sponsors/Ngocrongvat) the project.

## License

MIT — see [LICENSE](LICENSE).

## Acknowledgements

**XsNeural Memory** is a rebranded fork of the MIT-licensed
[neural-memory](https://github.com/nhadaututtheky/neural-memory) project by the
NeuralMemory Contributors. The original copyright and MIT license notices are
preserved in [LICENSE](LICENSE). Huge thanks to the upstream authors for the
foundational work.
