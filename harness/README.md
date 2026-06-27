# Manim agentic harness

A deterministic, resumable JavaScript orchestrator that turns a topic into a finished,
narrated Manim explainer video — held to a "would this publish on 3Blue1Brown?" bar.

Claude **subagents** (via the Agent SDK, in-process) run the creative/code stages; the
existing `.claude/skills/run-manim/render.sh` and `tts.py` run unchanged for the
deterministic stages. The harness owns ordering, idempotency, state, cost, a
self-correcting render loop, and a learning ledger (`HISTORY.md`) that improves every run.

## Setup

```bash
cd harness
npm install                 # installs @anthropic-ai/claude-agent-sdk
node make-video.mjs doctor  # check manim/ffmpeg/latex/node/sdk/auth
```

Auth: uses your existing Claude Code login if present, else `ANTHROPIC_API_KEY`.

## Use

```bash
node make-video.mjs new "cardinality from the naturals to the reals" --slug cardinality
node make-video.mjs status --slug cardinality          # stage table + costs
node make-video.mjs resume --slug cardinality          # continue from first stale stage
node make-video.mjs run    --slug cardinality --stage implement   # one stage (+ stale deps)
node make-video.mjs force  --slug cardinality --stage render_fix:S2_Rings
node make-video.mjs new "..." --slug foo --dry-run      # preview the plan, run nothing
```

Quality: `--quality l|m|h|k` (480p15 / 720p30 / 1080p60 / 4K; default `l` — iterate here).
Output: `media/videos/<slug>_full.mp4`. Length is **dynamic** — the author chooses it.

## Pipeline (DAG)

`author → art_director → storyboard_review (gate) → {narration, implement} → render_fix
→ narration_tts → mux → concat → qa (gate)`

- **Storyboard is the heavyweight phase.** `storyboard_review` loops the script/brief
  against the 3b1b bar before any animation is written.
- **`render_fix`** renders each scene, reads the resolved thumbnail, fixes the `.py`, and
  re-renders — bounded by an attempt cap. Correctness is judged on the actual frame.
- **`qa`** is the terminal gate: it only passes if the video is 3b1b-publishable, and can
  send specific scenes back to `render_fix`.

## Layout

```
make-video.mjs   CLI
STYLE.md         the fixed 3b1b quality bar (injected into creative stages, used as QA rubric)
HISTORY.md       the evolving learning ledger (read before every stage, appended as it learns)
lib/
  config.mjs        pinned models, budgets, quality, paths
  paths.mjs         canonical artifact paths per slug
  pipeline.mjs      Stage abstraction + DAG runner (topo, freshness, gates, retries)
  stages.mjs        the concrete DAG
  agent.mjs         SDK query() wrapper (STYLE+HISTORY+role injection, tool restriction, cost)
  deterministic.mjs render.sh / tts.py wrappers (parse VIDEO:/THUMB:/CONCAT:/MUX: markers)
  ledger.mjs        HISTORY.md read/append (atomic, validated)
  state.mjs         .harness/<slug>.json (atomic, freshness/hashing)
  log.mjs           JSONL run log + console
test/               node:test units — `npm test`
```

State lives in `../.harness/<slug>.json`; logs in `logs/`. Re-running a complete, fresh
stage is a no-op (skip-if-fresh); changing an upstream artifact cascades a re-run.

## Design rules

Single source of truth (wrap render.sh/tts.py/role prompts, never duplicate); DAG-as-data;
pinned models + fixed scene list for determinism; least-privilege tools per stage; atomic
writes; minimal deps (only the SDK; everything else is Node 24 built-ins).
