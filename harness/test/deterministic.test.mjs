import { test } from 'node:test';
import assert from 'node:assert/strict';
import { parseMarker } from '../lib/deterministic.mjs';

test('parseMarker extracts a VIDEO path', () => {
  const out = 'some log\nVIDEO: /a/b/S1_Hook.mp4\nTHUMB: /c/S1_Hook.thumb.png\n';
  assert.equal(parseMarker(out, 'VIDEO'), '/a/b/S1_Hook.mp4');
  assert.equal(parseMarker(out, 'THUMB'), '/c/S1_Hook.thumb.png');
});

test('parseMarker handles the MUX line with trailing detail', () => {
  const out = 'MUX: /x/S1_n.mp4  (v=3.0s a=4.1s -> 4.25s)\n';
  const marker = parseMarker(out, 'MUX');
  assert.equal(marker.split('  ')[0], '/x/S1_n.mp4');
});

test('parseMarker returns null when absent', () => {
  assert.equal(parseMarker('nothing here', 'VIDEO'), null);
});

test('parseMarker matches CONCAT and STILL', () => {
  assert.equal(parseMarker('CONCAT: /v/foo_full.mp4', 'CONCAT'), '/v/foo_full.mp4');
  assert.equal(parseMarker('STILL: /i/x.png', 'STILL'), '/i/x.png');
});
