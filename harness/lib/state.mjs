// state.mjs — per-video state.json: load/save (atomic), hashing, freshness primitives.
import { readFileSync, writeFileSync, renameSync, existsSync, mkdirSync, statSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { paths } from './config.mjs';
import { stateFile } from './paths.mjs';

export function loadState(slug) {
  const f = stateFile(slug);
  return existsSync(f) ? JSON.parse(readFileSync(f, 'utf8')) : null;
}

export function newState(slug, topic, quality) {
  return {
    slug, topic, quality,
    createdAt: new Date().toISOString(),
    scenes: [],
    stages: {},
    totalCostUsd: 0,
  };
}

export function saveState(state) {
  mkdirSync(paths.stateDir, { recursive: true });
  const f = stateFile(state.slug);
  const tmp = `${f}.tmp`;
  writeFileSync(tmp, JSON.stringify(state, null, 2));
  renameSync(tmp, f); // atomic on the same filesystem
}

export function fileHash(path) {
  if (!existsSync(path)) return null;
  return createHash('sha256').update(readFileSync(path)).digest('hex').slice(0, 16);
}

export function mtimeMs(path) {
  try { return statSync(path).mtimeMs; } catch { return 0; }
}

export const newestMtime = (list) => list.reduce((m, p) => Math.max(m, mtimeMs(p)), 0);
export const allExist = (list) => list.length > 0 && list.every((p) => existsSync(p));
