// deterministic.mjs — thin wrappers over the EXISTING render.sh / tts.py. These are
// the non-agent stages: pure subprocess calls whose output paths are parsed from the
// scripts' stdout markers (VIDEO:/THUMB:/STILL:/CONCAT:/MUX:), never guessed.
import { spawn } from 'node:child_process';
import { paths, TTS_ARGS } from './config.mjs';
import { logEvent } from './log.mjs';

/** Run a command to completion, capturing stdout/stderr. Never rejects. */
export function runShell(cmd, args, opts = {}) {
  return new Promise((resolve) => {
    const child = spawn(cmd, args, { cwd: opts.cwd || paths.repoRoot, env: process.env });
    let stdout = '', stderr = '';
    child.stdout.on('data', (d) => { stdout += d; if (opts.echo) process.stdout.write(d); });
    child.stderr.on('data', (d) => { stderr += d; if (opts.echo) process.stderr.write(d); });
    child.on('close', (code) => resolve({ code, stdout, stderr }));
    child.on('error', (e) => resolve({ code: -1, stdout, stderr: String(e) }));
  });
}

/** Pull a `KEY: value` marker line out of stdout. */
export function parseMarker(stdout, key) {
  const m = stdout.match(new RegExp(`^${key}:\\s*(.+)$`, 'm'));
  return m ? m[1].trim() : null;
}

export async function renderScene(sceneFile, sceneName, quality = 'l') {
  const r = await runShell(paths.renderSh, [sceneFile, sceneName, quality]);
  const video = parseMarker(r.stdout, 'VIDEO');
  const thumb = parseMarker(r.stdout, 'THUMB');
  const sheet = parseMarker(r.stdout, 'SHEET');
  logEvent({ kind: 'render', sceneName, quality, code: r.code, video, thumb, sheet });
  return { ...r, video, thumb, sheet, ok: r.code === 0 && !!video };
}

export async function renderStill(sceneFile, sceneName, quality = 'l') {
  const r = await runShell(paths.renderSh, ['-s', sceneFile, sceneName, quality]);
  const still = parseMarker(r.stdout, 'STILL');
  return { ...r, still, ok: r.code === 0 && !!still };
}

export async function muxScene(video, wav, outName) {
  const r = await runShell(paths.renderSh, ['mux', video, wav, outName]);
  // marker: "MUX: <path>  (v=…s a=…s -> …s)" — take the path before the double space.
  const marker = parseMarker(r.stdout, 'MUX');
  const out = marker ? marker.split('  ')[0].trim() : null;
  logEvent({ kind: 'mux', outName, code: r.code, out });
  return { ...r, out, ok: r.code === 0 && !!out };
}

export async function concatScenes(outName, sceneNames) {
  const r = await runShell(paths.renderSh, ['concat', outName, ...sceneNames]);
  const out = parseMarker(r.stdout, 'CONCAT');
  logEvent({ kind: 'concat', outName, scenes: sceneNames, code: r.code, out });
  return { ...r, out, ok: r.code === 0 && !!out };
}

export async function ttsBatch(txtDir, wavDir) {
  const r = await runShell(paths.venvTtsPython, [paths.ttsPy, 'batch', txtDir, wavDir, ...TTS_ARGS]);
  logEvent({ kind: 'tts', txtDir, wavDir, code: r.code });
  return { ...r, ok: r.code === 0 };
}

export async function doctor() {
  return runShell(paths.renderSh, ['doctor']);
}
