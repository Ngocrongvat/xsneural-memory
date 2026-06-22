#!/usr/bin/env node

/**
 * xsneural-memory-mcp — thin npm wrapper for the Python MCP server.
 *
 * Usage:
 *   npx xsneural-memory-mcp          # runs xsnmem-mcp (stdio transport)
 *   npx xsneural-memory-mcp --help   # shows help
 *
 * Requires: pip install xsneural-memory
 */

import { spawn } from "node:child_process";

const args = process.argv.slice(2);

// Try xsnmem-mcp first (installed via pip), fall back to python -m
const child = spawn("xsnmem-mcp", args, {
  stdio: "inherit",
  shell: true,
});

child.on("error", () => {
  // Fallback: python -m xsneural_memory.mcp
  const fallback = spawn("python", ["-m", "xsneural_memory.mcp", ...args], {
    stdio: "inherit",
    shell: true,
  });

  fallback.on("error", () => {
    process.stderr.write(
      "Error: xsneural-memory not found.\n" +
      "Install: pip install xsneural-memory\n" +
      "Docs: https://xsneuralmemory.theio.vn\n"
    );
    process.exit(1);
  });

  fallback.on("exit", (code) => process.exit(code ?? 1));
});

child.on("exit", (code) => process.exit(code ?? 0));
