# Anthropic Discord — #mcp-servers or #show-your-work

**Message:**

Hey! I built **XsNeural Memory** — an MCP server that gives Claude Code persistent memory across sessions.

Instead of RAG/vector search, it uses **spreading activation on a neural graph** — memories are typed neurons connected by typed synapses (CAUSED_BY, LEADS_TO, RESOLVED_BY, etc.), and recall works by activating related concepts through the graph.

**Quick setup:**
```
/plugin marketplace add Ngocrongvat/xsneural-memory
```
Or manual:
```json
{
  "mcpServers": {
    "xsneural-memory": {
      "command": "uvx",
      "args": ["xsneural-memory"]
    }
  }
}
```

**Features:** 63 MCP tools, proactive auto-save, habits tracking, connection explainer, multi-brain, local SQLite, optional embeddings (Ollama/Gemini/OpenAI).

**No API keys needed** for core recall — it's pure graph traversal.

GitHub: https://github.com/Ngocrongvat/xsneural-memory

Happy to answer any questions!
