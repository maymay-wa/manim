// config.mjs — pinned models, budgets, quality, and canonical paths.
// Everything tunable lives here so the rest of the harness stays declarative.
import { fileURLToPath } from 'node:url';
import { dirname, join, resolve } from 'node:path';

const HARNESS_DIR = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const REPO_ROOT = resolve(HARNESS_DIR, '..');
const SKILL_DIR = join(REPO_ROOT, '.claude', 'skills', 'run-manim');

export const paths = {
  harnessDir: HARNESS_DIR,
  repoRoot: REPO_ROOT,
  skillDir: SKILL_DIR,
  renderSh: join(SKILL_DIR, 'render.sh'),
  ttsPy: join(SKILL_DIR, 'tts.py'),
  patternsMd: join(SKILL_DIR, 'PATTERNS.md'),
  directorMd: join(SKILL_DIR, 'director.md'),
  authorMd: join(SKILL_DIR, 'author.md'),
  artDirectorMd: join(SKILL_DIR, 'art-director.md'),
  scriptTemplateMd: join(SKILL_DIR, 'script-template.md'),
  briefTemplateMd: join(SKILL_DIR, 'brief-template.md'),
  venvTtsPython: join(REPO_ROOT, '.venv-tts', 'bin', 'python'),
  styleMd: join(HARNESS_DIR, 'STYLE.md'),
  historyMd: join(HARNESS_DIR, 'HISTORY.md'),
  stateDir: join(REPO_ROOT, '.harness'),
  logDir: join(HARNESS_DIR, 'logs'),
};

// Pinned model ids — determinism. Bump deliberately, never silently.
const OPUS = 'claude-opus-4-8';
export const MODELS = {
  author: OPUS,
  art_director: OPUS,
  storyboard_review: OPUS,
  narration: OPUS,
  implement: OPUS,
  render_fix: OPUS,
  qa: OPUS,
};

// Effort allocation: storyboard stages get the largest budgets and gate loops.
export const BUDGETS = {
  author: { maxTurns: 50 },
  art_director: { maxTurns: 40 },
  storyboard_review: { maxTurns: 40, maxGateIterations: 4 },
  narration: { maxTurns: 25 },
  implement: { maxTurns: 80 },
  render_fix: { maxTurns: 50, maxFixAttempts: 4 },
  qa: { maxTurns: 30, maxGateIterations: 3 },
};

export const DEFAULT_QUALITY = 'l';
// tts.py flags — lower --cfg = slower, more deliberate narration (see SKILL.md gotchas).
export const TTS_ARGS = ['--exaggeration', '0.45', '--cfg', '0.4'];
// Manim contends on the media/ cache, so keep render concurrency low.
export const RENDER_CONCURRENCY = 1;
