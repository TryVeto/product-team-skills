import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import path from "node:path";
import { test } from "node:test";
import { fileURLToPath } from "node:url";

const gate = fileURLToPath(new URL("./interact.mjs", import.meta.url));

function runStep(t, step, exitCode) {
  const folder = mkdtempSync(path.join(path.dirname(gate), ".interact-test-"));
  t.after(() => rmSync(folder, { recursive: true, force: true }));
  const page = path.join(folder, "fixture.html");
  const steps = path.join(folder, "steps.json");
  writeFileSync(page, `<!doctype html>
    <p hidden>Old search result</p>
    <p>Old search result</p>
    <p hidden>Hidden result</p>`);
  writeFileSync(steps, JSON.stringify([step]));
  const run = spawnSync(process.execPath, [gate, page, "--steps", steps, "--out", folder], {
    encoding: "utf8", timeout: 30_000,
  });
  assert.ifError(run.error);
  assert.equal(run.status, exitCode, run.stderr || run.stdout);
  return JSON.parse(readFileSync(path.join(folder, "observation.json"), "utf8")).steps[0];
}

test("expect_no_text fails if a visible match follows a hidden match", (t) => {
  const result = runStep(t, { do: "expect_no_text", text: "Old search result" }, 1);
  assert.equal(result.result, "fail");
  assert.equal(result.detail, "text is present");
});

test("expect_text finds a visible match after a hidden match", (t) => {
  const result = runStep(t, { do: "expect_text", text: "Old search result" }, 0);
  assert.equal(result.result, "ok");
});

test("expect_no_text passes when the only match is hidden", (t) => {
  const result = runStep(t, { do: "expect_no_text", text: "Hidden result" }, 0);
  assert.equal(result.result, "ok");
});
