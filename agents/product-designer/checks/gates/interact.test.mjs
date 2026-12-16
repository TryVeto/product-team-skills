import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import path from "node:path";
import { test } from "node:test";
import { fileURLToPath } from "node:url";

const gate = fileURLToPath(new URL("./interact.mjs", import.meta.url));
const text = "3 Halvorsen files";
const hidden = `<div hidden>${text}</div>`;
const visible = `<p>${text}</p>`;

function observe(t, html, ...steps) {
  const dir = mkdtempSync(path.join(path.dirname(gate), ".interact-test-"));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const page = path.join(dir, "page.html");
  const stepsFile = path.join(dir, "steps.json");
  writeFileSync(page, `<!doctype html><html lang="en"><body>${html}</body></html>`);
  writeFileSync(stepsFile, JSON.stringify(steps.map((step) => ({ do: step, text }))));
  const run = spawnSync(process.execPath, [gate, page, "--steps", stepsFile, "--out", dir],
    { encoding: "utf8", timeout: 15000 });
  assert.ifError(run.error);
  assert.ok(run.status === 0 || run.status === 1, run.stderr || run.stdout);
  const report = JSON.parse(readFileSync(path.join(dir, "observation.json"), "utf8"));
  return { status: run.status, results: report.steps.map((step) => step.result) };
}

test("expect_text finds a visible result after a hidden copy", (t) => {
  assert.deepEqual(observe(t, hidden + visible, "expect_text"), { status: 0, results: ["ok"] });
});

test("expect_no_text fails on a visible stale result after a hidden copy", (t) => {
  assert.deepEqual(observe(t, hidden + visible, "expect_no_text", "expect_text"),
    { status: 1, results: ["fail", "not_run"] });
});

test("hidden text alone does not count as visible", (t) => {
  assert.deepEqual(observe(t, hidden, "expect_no_text", "expect_text"),
    { status: 1, results: ["ok", "fail"] });
});
