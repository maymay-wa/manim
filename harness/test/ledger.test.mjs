import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, writeFileSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { appendLesson } from '../lib/ledger.mjs';

function tmpHistory() {
  const dir = mkdtempSync(join(tmpdir(), 'ledger-'));
  const f = join(dir, 'HISTORY.md');
  writeFileSync(f, '# HISTORY\n\n## Bugs & Fixes\n\n## Conclusions\n\n## Best Practices — Animation / Design\n');
  return f;
}

test('appendLesson inserts under the right section, newest-first', () => {
  const f = tmpHistory();
  appendLesson({ type: 'bug', title: 'first', body: 'one' }, f);
  appendLesson({ type: 'bug', title: 'second', body: 'two' }, f);
  const text = readFileSync(f, 'utf8');
  const bugs = text.slice(text.indexOf('## Bugs & Fixes'), text.indexOf('## Conclusions'));
  assert.ok(bugs.includes('first') && bugs.includes('second'));
  assert.ok(bugs.indexOf('second') < bugs.indexOf('first'), 'newest entry should be first');
});

test('appendLesson includes context and date', () => {
  const f = tmpHistory();
  appendLesson({ type: 'practice', title: 'use waits', body: 'silence is pedagogy', slug: 'cardinality', scene: 'S1_Hook' }, f);
  const text = readFileSync(f, 'utf8');
  assert.ok(/\d{4}-\d{2}-\d{2}/.test(text));
  assert.ok(text.includes('slug:cardinality scene:S1_Hook'));
});

test('appendLesson validates type and required fields', () => {
  const f = tmpHistory();
  assert.throws(() => appendLesson({ type: 'nope', title: 't', body: 'b' }, f), /unknown lesson type/);
  assert.throws(() => appendLesson({ type: 'bug', title: '', body: 'b' }, f), /title/);
  assert.throws(() => appendLesson({ type: 'bug', title: 't', body: '' }, f), /body/);
});
