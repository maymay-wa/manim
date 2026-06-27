#!/usr/bin/env node
// make-video.mjs — CLI for the Manim agentic harness.
//   new "<topic>" --slug foo [--quality l|m|h|k]   create + run a video end-to-end
//   resume --slug foo                               continue from the first stale stage
//   run --slug foo --stage implement                run one stage (+ its stale deps)
//   force --slug foo --stage render_fix[:S2_Rings]  invalidate a stage/scene, then run
//   status --slug foo                               stage table + costs
//   doctor                                          toolchain + node/sdk/auth check
//   (any run command) --dry-run                     print the plan, execute nothing
import { parseArgs } from 'node:util';
import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { paths, DEFAULT_QUALITY } from './lib/config.mjs';
import { loadState, newState, saveState } from './lib/state.mjs';
import { buildStages, readScenes } from './lib/stages.mjs';
import { runPipeline, planRows, topoSort } from './lib/pipeline.mjs';
import { doctor as renderDoctor } from './lib/deterministic.mjs';
import { scenesJson } from './lib/paths.mjs';
import { initRunLog } from './lib/log.mjs';
import * as log from './lib/log.mjs';

const QUALITIES = ['l', 'm', 'h', 'k'];

const { values: flags, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    slug: { type: 'string' },
    quality: { type: 'string', default: DEFAULT_QUALITY },
    stage: { type: 'string' },
    'dry-run': { type: 'boolean', default: false },
  },
});

const cmd = positionals[0];

function makeCtx(state) {
  return {
    slug: state.slug, topic: state.topic, quality: state.quality, state,
    gateFeedback: {}, retryFeedback: {},
    getScenes() {
      const s = readScenes(state.slug);
      if (!s.length) throw new Error(`no scene list yet — the author stage must run first (${scenesJson(state.slug)} missing or empty)`);
      return s;
    },
  };
}

function requireState(slug) {
  if (!slug) die('missing --slug');
  const st = loadState(slug);
  if (!st) die(`no state for slug "${slug}" — create it with: make-video new "<topic>" --slug ${slug}`);
  return st;
}

function die(msg) { log.err(msg); process.exit(1); }

async function execute(state, { force = new Set(), only = null } = {}) {
  const ctx = makeCtx(state);
  const stages = buildStages();
  if (flags['dry-run']) {
    log.info(`Plan for "${state.slug}" (topological order):`);
    for (const row of planRows(stages, ctx, force)) {
      const tag = row.willRun ? `${log.C.yellow}RUN ${log.C.reset}` : `${log.C.green}skip${log.C.reset}`;
      console.log(`  [${tag}] ${row.id.padEnd(18)} ${log.C.gray}${row.kind}; deps: ${row.dependsOn.join(',') || '—'}${log.C.reset}`);
    }
    return;
  }
  initRunLog(state.slug);
  try {
    await runPipeline(stages, ctx, { force, only });
    log.ok(`Done. State: ${join(paths.stateDir, state.slug + '.json')}`);
  } catch (e) {
    saveState(state);
    die(`pipeline stopped: ${e.message}`);
  }
}

switch (cmd) {
  case 'new': {
    const topic = positionals[1];
    if (!topic) die('usage: make-video new "<topic>" --slug <slug> [--quality l|m|h|k]');
    if (!flags.slug) die('missing --slug');
    if (!QUALITIES.includes(flags.quality)) die(`--quality must be one of ${QUALITIES.join('|')}`);
    if (loadState(flags.slug)) die(`slug "${flags.slug}" already exists — use resume, or pick another slug`);
    const state = newState(flags.slug, topic, flags.quality);
    saveState(state);
    log.info(`Created "${flags.slug}" — topic: ${topic} (quality ${flags.quality})`);
    await execute(state);
    break;
  }
  case 'resume': {
    await execute(requireState(flags.slug));
    break;
  }
  case 'run': {
    if (!flags.stage) die('run requires --stage <id>');
    await execute(requireState(flags.slug), { only: flags.stage });
    break;
  }
  case 'force': {
    if (!flags.stage) die('force requires --stage <id>[:scene]');
    const state = requireState(flags.slug);
    const [stage, scene] = flags.stage.split(':');
    if (scene) {
      const ps = state.stages?.[stage]?.perScene;
      if (ps?.[scene]) { ps[scene].status = 'pending'; log.info(`reset ${stage}:${scene}`); }
    }
    if (state.stages?.[stage]) state.stages[stage].status = 'pending';
    saveState(state);
    await execute(state, { force: new Set([stage]) });
    break;
  }
  case 'status': {
    const state = requireState(flags.slug);
    const ctx = makeCtx(state);
    log.info(`${state.slug} — ${state.topic}  ${log.C.gray}(quality ${state.quality})${log.C.reset}`);
    if (state.scenes?.length) log.dim(`  scenes: ${state.scenes.join(', ')}`);
    for (const s of topoSort(buildStages())) {
      const st = state.stages[s.id] || { status: 'pending' };
      const color = st.status === 'complete' ? log.C.green : st.status === 'blocked' ? log.C.red : log.C.gray;
      const cost = st.costUsd ? ` $${st.costUsd.toFixed(4)}` : '';
      const iters = st.gateIterations ? ` gate×${st.gateIterations}` : '';
      console.log(`  ${color}${(st.status || 'pending').padEnd(9)}${log.C.reset} ${s.id}${cost}${iters}`);
    }
    console.log(`  ${log.C.bold}total $${(state.totalCostUsd || 0).toFixed(4)}${log.C.reset}`);
    void ctx;
    break;
  }
  case 'doctor': {
    const r = await renderDoctor();
    process.stdout.write(r.stdout);
    if (r.stderr) process.stderr.write(r.stderr);
    console.log('---');
    console.log(`node:   ${process.version}`);
    const sdk = existsSync(join(paths.harnessDir, 'node_modules', '@anthropic-ai', 'claude-agent-sdk'));
    console.log(`sdk:    ${sdk ? 'installed' : 'MISSING — run: npm install (in harness/)'}`);
    const auth = process.env.ANTHROPIC_API_KEY ? 'ANTHROPIC_API_KEY set' : 'no API key env (will use Claude Code login if present)';
    console.log(`auth:   ${auth}`);
    console.log(`tts py: ${existsSync(paths.venvTtsPython) ? 'present' : 'MISSING (.venv-tts) — narration TTS will fail'}`);
    break;
  }
  default:
    console.log(`make-video — Manim agentic harness

  new "<topic>" --slug <slug> [--quality l|m|h|k]
  resume --slug <slug>
  run --slug <slug> --stage <id>
  force --slug <slug> --stage <id>[:scene]
  status --slug <slug>
  doctor
  (add --dry-run to any run command to preview the plan)`);
    if (cmd && cmd !== 'help') process.exit(1);
}
