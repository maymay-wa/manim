import { test } from 'node:test';
import assert from 'node:assert/strict';
import { topoSort, depClosure, defaultFresh, isFresh } from '../lib/pipeline.mjs';
import { buildStages } from '../lib/stages.mjs';

const s = (id, dependsOn = []) => ({ id, kind: 'agent', dependsOn, outputs: () => [] });

test('topoSort orders dependencies before dependents', () => {
  const order = topoSort([s('c', ['b']), s('a'), s('b', ['a'])]).map((x) => x.id);
  assert.ok(order.indexOf('a') < order.indexOf('b'));
  assert.ok(order.indexOf('b') < order.indexOf('c'));
});

test('topoSort throws on a cycle', () => {
  assert.throws(() => topoSort([s('a', ['b']), s('b', ['a'])]), /cycle/);
});

test('topoSort throws on an unknown dependency', () => {
  assert.throws(() => topoSort([s('a', ['ghost'])]), /unknown/);
});

test('depClosure returns transitive deps', () => {
  const stages = [s('a'), s('b', ['a']), s('c', ['b'])];
  assert.deepEqual([...depClosure('c', stages)].sort(), ['a', 'b']);
});

test('defaultFresh is false when outputs are missing', () => {
  const stage = { outputs: () => ['/no/such/file/ever.xyz'], inputs: () => [] };
  assert.equal(defaultFresh(stage, {}), false);
});

test('custom fresh() override is used', () => {
  let called = false;
  const stage = { fresh: () => { called = true; return true; }, outputs: () => [] };
  assert.equal(isFresh(stage, {}), true);
  assert.ok(called);
});

test('the real pipeline graph topo-sorts (no cycles) with expected stages', () => {
  const ids = topoSort(buildStages()).map((x) => x.id);
  for (const expected of ['author', 'art_director', 'storyboard_review', 'narration', 'implement', 'render_fix', 'narration_tts', 'mux', 'concat', 'qa']) {
    assert.ok(ids.includes(expected), `missing stage ${expected}`);
  }
  assert.ok(ids.indexOf('storyboard_review') < ids.indexOf('implement'), 'storyboard must gate before implement');
  assert.ok(ids.indexOf('implement') < ids.indexOf('render_fix'));
  assert.ok(ids.indexOf('concat') < ids.indexOf('qa'), 'qa is terminal');
});
