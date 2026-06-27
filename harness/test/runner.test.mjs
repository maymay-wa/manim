import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, writeFileSync, rmSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { runPipeline } from '../lib/pipeline.mjs';
import { stateFile } from '../lib/paths.mjs';

// Synthetic stages that create their output files so the real freshness logic applies.
function synthStages(dir, order, opts = {}) {
  const mk = (id, deps = [], extra = {}) => ({
    id, kind: 'deterministic', dependsOn: deps,
    outputs: () => [join(dir, id)],
    inputs: () => deps.map((d) => join(dir, d)),
    run: async () => { order.push(id); await new Promise((r) => setTimeout(r, 2)); writeFileSync(join(dir, id), `${Date.now()}`); },
    ...extra,
  });
  return opts.build(mk);
}

function cleanup(slug, dir) {
  try { rmSync(stateFile(slug), { force: true }); } catch {}
  try { rmSync(dir, { recursive: true, force: true }); } catch {}
}

test('runPipeline runs dependencies before dependents and skips when fresh', async () => {
  const dir = mkdtempSync(join(tmpdir(), 'run-'));
  const slug = '_runnertest_order';
  const order = [];
  const state = { slug, stages: {}, totalCostUsd: 0 };
  const stages = synthStages(dir, order, { build: (mk) => [mk('b', ['a']), mk('a'), mk('c', ['b'])] });
  try {
    await runPipeline(stages, { state }, {});
    assert.deepEqual(order, ['a', 'b', 'c']);
    assert.equal(state.stages.c.status, 'complete');
    // Re-run: everything is fresh, nothing runs again.
    const order2 = [];
    const stages2 = synthStages(dir, order2, { build: (mk) => [mk('b', ['a']), mk('a'), mk('c', ['b'])] });
    await runPipeline(stages2, { state }, {});
    assert.deepEqual(order2, []);
  } finally { cleanup(slug, dir); }
});

test('a failing gate sends work back, then converges', async () => {
  const dir = mkdtempSync(join(tmpdir(), 'run-'));
  const slug = '_runnertest_gate';
  const order = [];
  const state = { slug, stages: {}, totalCostUsd: 0 };
  const verdicts = [{ pass: false, sendBackTo: ['a'] }, { pass: true }];
  const stages = synthStages(dir, order, {
    build: (mk) => [mk('a'), mk('g', ['a'], { gate: async () => verdicts.shift(), maxGateIterations: 5 })],
  });
  try {
    await runPipeline(stages, { state }, {});
    // a runs, g runs (fail), a re-runs, g re-runs (pass)
    assert.deepEqual(order, ['a', 'g', 'a', 'g']);
    assert.equal(state.stages.g.status, 'complete');
    assert.equal(state.stages.g.gateIterations, 1);
  } finally { cleanup(slug, dir); }
});

test('a previously-blocked stage is retried on a fresh runPipeline', async () => {
  const dir = mkdtempSync(join(tmpdir(), 'run-'));
  const slug = '_runnertest_blocked';
  const order = [];
  const state = { slug, stages: { a: { status: 'blocked', gateIterations: 9 } }, totalCostUsd: 0 };
  const stages = synthStages(dir, order, { build: (mk) => [mk('a')] });
  try {
    await runPipeline(stages, { state }, {});
    assert.deepEqual(order, ['a']);
    assert.equal(state.stages.a.status, 'complete');
    assert.equal(state.stages.a.gateIterations, 0);
  } finally { cleanup(slug, dir); }
});
