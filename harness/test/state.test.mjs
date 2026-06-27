import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, writeFileSync, utimesSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { allExist, newestMtime, newState } from '../lib/state.mjs';

test('allExist is false for an empty list and for missing files', () => {
  assert.equal(allExist([]), false);
  assert.equal(allExist(['/nope/x']), false);
});

test('newestMtime reflects file ordering', () => {
  const dir = mkdtempSync(join(tmpdir(), 'state-'));
  const a = join(dir, 'a'); const b = join(dir, 'b');
  writeFileSync(a, 'a'); writeFileSync(b, 'b');
  const old = new Date('2000-01-01'); const now = new Date();
  utimesSync(a, old, old); utimesSync(b, now, now);
  assert.ok(newestMtime([b]) > newestMtime([a]));
  assert.equal(allExist([a, b]), true);
});

test('newState has the expected shape', () => {
  const st = newState('foo', 'a topic', 'l');
  assert.equal(st.slug, 'foo');
  assert.equal(st.quality, 'l');
  assert.deepEqual(st.scenes, []);
  assert.deepEqual(st.stages, {});
  assert.equal(st.totalCostUsd, 0);
});
