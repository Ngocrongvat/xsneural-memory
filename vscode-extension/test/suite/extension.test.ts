/**
 * Integration tests for the XsNeuralMemory VS Code extension.
 *
 * Runs inside the VS Code Extension Development Host via @vscode/test-electron.
 */

import * as assert from "assert";
import * as vscode from "vscode";

suite("Extension", () => {
  test("extension should be present", () => {
    const ext = vscode.extensions.getExtension("xsneuralmemory.xsneuralmemory");
    assert.ok(ext, "Extension not found in registry");
  });

  test("all commands should be registered", async () => {
    const allCommands = await vscode.commands.getCommands(true);

    const expected = [
      "xsneuralmemory.encode",
      "xsneuralmemory.encodeInput",
      "xsneuralmemory.recall",
      "xsneuralmemory.openGraph",
      "xsneuralmemory.switchBrain",
      "xsneuralmemory.createBrain",
      "xsneuralmemory.refreshMemories",
      "xsneuralmemory.startServer",
      "xsneuralmemory.connectServer",
      "xsneuralmemory.recallFromTree",
    ];

    for (const cmd of expected) {
      assert.ok(
        allCommands.includes(cmd),
        `Command "${cmd}" not registered`,
      );
    }
  });

  test("configuration defaults should be set", () => {
    const config = vscode.workspace.getConfiguration("xsneuralmemory");

    assert.strictEqual(config.get("pythonPath"), "python");
    assert.strictEqual(config.get("autoStart"), false);
    assert.strictEqual(config.get("serverUrl"), "http://127.0.0.1:8000");
    assert.strictEqual(config.get("graphNodeLimit"), 1000);
    assert.strictEqual(config.get("codeLensEnabled"), true);

    const triggers = config.get<string[]>("commentTriggers");
    assert.ok(Array.isArray(triggers));
    assert.ok(triggers!.includes("remember:"));
    assert.ok(triggers!.includes("note:"));
    assert.ok(triggers!.includes("decision:"));
    assert.ok(triggers!.includes("todo:"));
  });
});
