// pipeline.mjs — the deterministic DAG runner. Stages are declared as data in
// stages.mjs; this file is the mechanism: topological order, freshness-based skip,
// retries, and bounded quality-gate loops. State is persisted after every stage so a
// run is always resumable.
import { saveState, allExist, newestMtime } from './state.mjs';
import * as log from './log.mjs';

/**
 * @typedef {Object} Stage
 * @property {string} id
 * @property {'agent'|'deterministic'} kind
 * @property {string[]} dependsOn
 * @property {(ctx:any)=>string[]} outputs   artifact paths, for skip-if-fresh
 * @property {(ctx:any)=>string[]} [inputs]  upstream artifacts this reads
 * @property {(ctx:any)=>Promise<{costUsd?:number}|void>} run
 * @property {(ctx:any)=>boolean} [fresh]    override the default mtime freshness check
 * @property {(ctx:any)=>Promise<{pass:boolean,feedback?:string,sendBackTo?:string[]}>} [gate]
 * @property {number} [maxAttempts]
 * @property {number} [maxGateIterations]
 */

export class StageBlocked extends Error {}

/** Kahn topological sort; throws on cycle or unknown dependency. */
export function topoSort(stages) {
  const byId = new Map(stages.map((s) => [s.id, s]));
  const indeg = new Map(stages.map((s) => [s.id, 0]));
  for (const s of stages) {
    for (const d of s.dependsOn) {
      if (!byId.has(d)) throw new Error(`stage "${s.id}" depends on unknown stage "${d}"`);
      indeg.set(s.id, indeg.get(s.id) + 1);
    }
  }
  const queue = stages.filter((s) => indeg.get(s.id) === 0).map((s) => s.id);
  const order = [];
  while (queue.length) {
    const id = queue.shift();
    order.push(id);
    for (const s of stages) {
      if (s.dependsOn.includes(id)) {
        indeg.set(s.id, indeg.get(s.id) - 1);
        if (indeg.get(s.id) === 0) queue.push(s.id);
      }
    }
  }
  if (order.length !== stages.length) throw new Error('cycle detected in stage graph');
  return order.map((id) => byId.get(id));
}

export function defaultFresh(stage, ctx) {
  const outs = stage.outputs(ctx);
  if (!allExist(outs)) return false;
  const ins = stage.inputs ? stage.inputs(ctx) : [];
  if (ins.length === 0) return true;
  return newestMtime(outs) >= newestMtime(ins);
}

export const isFresh = (stage, ctx) => (stage.fresh ? stage.fresh(ctx) : defaultFresh(stage, ctx));

/** Transitive dependency set of a stage id (for `run --stage X`). */
export function depClosure(id, stages) {
  const byId = new Map(stages.map((s) => [s.id, s]));
  const out = new Set();
  const visit = (x) => { for (const d of byId.get(x).dependsOn) { if (!out.has(d)) { out.add(d); visit(d); } } };
  visit(id);
  return out;
}

export function planRows(stages, ctx, force = new Set()) {
  const ordered = topoSort(stages);
  return ordered.map((s) => {
    const done = ctx.state.stages[s.id]?.status === 'complete';
    const fresh = isFresh(s, ctx);
    const willRun = force.has(s.id) || !(done && fresh);
    return { id: s.id, kind: s.kind, dependsOn: s.dependsOn, willRun, done, fresh };
  });
}

async function runStage(stage, ctx, force) {
  const { state } = ctx;
  const s = (state.stages[stage.id] ||= { status: 'pending', attempts: 0, costUsd: 0 });
  const max = stage.maxAttempts || 2;

  for (let attempt = 1; attempt <= max; attempt++) {
    s.status = 'running';
    s.startedAt = new Date().toISOString();
    log.info(`▶ ${stage.id} ${log.C.gray}(${stage.kind}, attempt ${attempt}/${max})${log.C.reset}`);
    try {
      const res = (await stage.run(ctx)) || {};
      if (res.costUsd) { s.costUsd = (s.costUsd || 0) + res.costUsd; state.totalCostUsd += res.costUsd; }

      if (stage.gate) {
        const verdict = await stage.gate(ctx);
        s.lastGate = { pass: verdict.pass, feedback: verdict.feedback };
        if (!verdict.pass) {
          const iters = (s.gateIterations || 0) + 1;
          s.gateIterations = iters;
          const maxIters = stage.maxGateIterations || 3;
          if (iters >= maxIters) {
            s.status = 'blocked';
            throw new StageBlocked(`${stage.id} gate did not pass within ${maxIters} iterations: ${verdict.feedback || ''}`);
          }
          const targets = verdict.sendBackTo?.length ? verdict.sendBackTo : stage.dependsOn;
          for (const t of targets) if (state.stages[t]) state.stages[t].status = 'pending';
          (ctx.gateFeedback ||= {})[stage.id] = verdict.feedback || '';
          s.status = 'pending'; // gate re-runs once its targets are rebuilt
          log.warn(`${stage.id} gate failed (iter ${iters}/${maxIters}); sending back: ${targets.join(', ')}`);
          return;
        }
      }

      s.status = 'complete';
      s.endedAt = new Date().toISOString();
      s.attempts = attempt;
      force.delete(stage.id);
      log.ok(`${stage.id} complete${s.costUsd ? ` ${log.C.gray}($${s.costUsd.toFixed(4)})${log.C.reset}` : ''}`);
      return;
    } catch (e) {
      if (e instanceof StageBlocked) throw e;
      s.attempts = attempt;
      s.lastError = String(e?.message || e);
      log.warn(`${stage.id} attempt ${attempt} failed: ${s.lastError}`);
      (ctx.retryFeedback ||= {})[stage.id] = s.lastError;
      if (attempt === max) { s.status = 'blocked'; throw e; }
    }
  }
}

/**
 * Execute the pipeline. Repeatedly runs the first topologically-ready stage that is
 * not yet satisfied (complete + fresh), until everything is satisfied. Gate failures
 * reset their upstream targets, which the scan then re-runs — that is how the bounded
 * storyboard/QA loops work without special-casing them in the scan.
 */
export async function runPipeline(stages, ctx, opts = {}) {
  const { force = new Set(), only = null } = opts;
  const ordered = topoSort(stages);
  const byId = new Map(stages.map((s) => [s.id, s]));
  const { state } = ctx;

  // An explicit (re)run means "try to make progress again": give previously-blocked
  // stages a fresh attempt/gate budget so a resume isn't dead-on-arrival.
  for (const st of Object.values(state.stages)) {
    if (st.status === 'blocked') { st.status = 'pending'; st.gateIterations = 0; }
  }
  const allowed = only ? new Set([only, ...depClosure(only, stages)]) : null;

  const satisfied = (stage) =>
    !force.has(stage.id) && state.stages[stage.id]?.status === 'complete' && isFresh(stage, ctx);

  let guard = 0;
  for (;;) {
    if (guard++ > 1000) throw new Error('pipeline guard tripped — likely a gate that never converges');
    const next = ordered.find((s) => {
      if (allowed && !allowed.has(s.id)) return false;
      if (satisfied(s)) return false;
      return s.dependsOn.every((d) => satisfied(byId.get(d)));
    });
    if (!next) break;
    await runStage(next, ctx, force);
    saveState(state);
  }
  saveState(state);
}
