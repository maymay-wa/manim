// log.mjs — structured JSONL run log + minimal colored console.
import { appendFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { paths } from './config.mjs';

let runLogPath = null;

export function initRunLog(slug) {
  mkdirSync(paths.logDir, { recursive: true });
  const ts = new Date().toISOString().replace(/[:.]/g, '-');
  runLogPath = join(paths.logDir, `${slug}-${ts}.jsonl`);
  return runLogPath;
}

export function logEvent(event) {
  if (!runLogPath) return;
  appendFileSync(runLogPath, JSON.stringify({ t: new Date().toISOString(), ...event }) + '\n');
}

export const C = {
  gray: '\x1b[90m', green: '\x1b[32m', yellow: '\x1b[33m', red: '\x1b[31m',
  cyan: '\x1b[36m', bold: '\x1b[1m', reset: '\x1b[0m',
};

export const info = (m) => console.log(`${C.cyan}›${C.reset} ${m}`);
export const ok = (m) => console.log(`${C.green}✓${C.reset} ${m}`);
export const warn = (m) => console.log(`${C.yellow}!${C.reset} ${m}`);
export const err = (m) => console.log(`${C.red}✗${C.reset} ${m}`);
export const dim = (m) => console.log(`${C.gray}${m}${C.reset}`);
