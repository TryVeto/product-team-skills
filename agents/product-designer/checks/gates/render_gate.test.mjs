import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { test } from "node:test";

const gate = fileURLToPath(new URL("./render_gate.mjs", import.meta.url));

for (const [mode, doctype] of [["standards", "<!doctype html>"], ["quirks", ""]]) {
  test(`V4 detects page overflow at a narrow width in ${mode} mode`, (t) => {
    const folder = fs.mkdtempSync(path.join(os.tmpdir(), "render-gate-"));
    t.after(() => fs.rmSync(folder, { recursive: true, force: true }));
    const states = path.join(folder, "states");
    fs.mkdirSync(states);
    fs.writeFileSync(path.join(states, "calendar.html"), `${doctype}
      <style>html { min-width: 720px; }</style>
      <main>Calendar</main>`);
    fs.writeFileSync(path.join(states, "inbox.html"), `${doctype}<main>Inbox</main>`);

    const run = spawnSync(process.execPath, [gate, folder, "--widths", "1180,640"], { encoding: "utf8" });
    assert.ifError(run.error);
    assert.equal(run.status, 1, run.stderr || run.stdout);
    const { findings } = JSON.parse(fs.readFileSync(path.join(folder, "render.json"), "utf8"));
    assert.deepEqual(findings, [{
      code: "V4", state: "calendar.html", width: 640,
      detail: "content is 720px wide in a 640px window",
    }]);
  });
}
