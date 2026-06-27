// stages.mjs — the concrete pipeline, declared as data. Deterministic stages call the
// existing render.sh/tts.py; agent stages call runAgent with a restricted toolset. The
// scene list the author emits (scenes/<slug>.scenes.json) is the spine every downstream
// stage iterates.
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { paths, MODELS, BUDGETS } from './config.mjs';
import {
  repoRoot, rel, scriptMd, scenesJson, briefMd, reviewMd, scenesPy, qaMd,
  narrationDir, narrationTxt, narrationWavDir, narrationWav, muxedScene, fullVideo,
} from './paths.mjs';
import { runAgent } from './agent.mjs';
import {
  renderScene, muxScene, concatScenes, ttsBatch,
} from './deterministic.mjs';
import { appendLesson } from './ledger.mjs';
import { mtimeMs } from './state.mjs';
import * as log from './log.mjs';

// ── contracts & helpers ──────────────────────────────────────────────────────
const IDENT = /^[A-Za-z_][A-Za-z0-9_]*$/;
const QDIR = { l: '480p15', m: '720p30', h: '1080p60', k: '2160p60' };
const renderedScene = (slug, scene, q) => join(repoRoot, 'media', 'videos', slug, QDIR[q], `${scene}.mp4`);

export function readScenes(slug) {
  const f = scenesJson(slug);
  if (!existsSync(f)) return [];
  try {
    const j = JSON.parse(readFileSync(f, 'utf8'));
    return Array.isArray(j.scenes) ? j.scenes : [];
  } catch { return []; }
}

function validateScenesContract(slug) {
  const f = scenesJson(slug);
  if (!existsSync(f)) throw new Error(`author did not write ${rel(f)}`);
  let j;
  try { j = JSON.parse(readFileSync(f, 'utf8')); }
  catch (e) { throw new Error(`${rel(f)} is not valid JSON: ${e.message}`); }
  if (!Array.isArray(j.scenes) || j.scenes.length === 0) throw new Error(`${rel(f)}: "scenes" must be a non-empty array`);
  for (const s of j.scenes) if (!IDENT.test(s)) throw new Error(`${rel(f)}: "${s}" is not a valid Python class name`);
  if (!existsSync(scriptMd(slug))) throw new Error(`author did not write ${rel(scriptMd(slug))}`);
  return j.scenes;
}

/** Pull the last ```json {...}``` block out of a file as a verdict object. */
function parseVerdict(file) {
  if (!existsSync(file)) return null;
  const blocks = [...readFileSync(file, 'utf8').matchAll(/```json\s*([\s\S]*?)```/g)];
  if (!blocks.length) return null;
  try { return JSON.parse(blocks.at(-1)[1]); } catch { return null; }
}

/** Feedback injected back into an agent prompt on retry or gate send-back. */
function feedback(ctx, stageId, gateId) {
  let s = '';
  const g = gateId && ctx.gateFeedback?.[gateId];
  const r = ctx.retryFeedback?.[stageId];
  if (g) s += `\n\n## Reviewer feedback to address\nThe storyboard review sent this back. Resolve it specifically before continuing:\n${g}`;
  if (r) s += `\n\n## Previous attempt failed validation\n${r}\nFix exactly this.`;
  return s;
}

// The concrete defect checklist every visual judge runs against — these are the failure
// modes that separate "it renders" from "publishable". Used by render_fix and qa.
export const VISUAL_CHECKLIST = `Go through every item explicitly:
- Overlapping or colliding text/objects; labels stacked on each other or sitting on the figure.
- Anything off-screen or clipped at the frame edge.
- Text too small to read, or inconsistent font sizes (e.g. a label bigger than the thing it labels).
- Objects mis-sized relative to each other or the frame (too big, too small, wrong proportion).
- Clutter — too much on screen at once; missing focal isolation/dimming of inactive elements.
- Colors that clash or break the identity-preserving palette (a concept that silently changed color).
- Motion too fast to follow, or animations that never resolve / leave stray artifacts.
- Math that doesn't match the narration, or symbols introduced before their geometry exists.
- Sloppy alignment/spacing; nothing should look accidentally placed.`;

// ── stage definitions ────────────────────────────────────────────────────────
export function buildStages() {
  return [
    {
      id: 'author', kind: 'agent', dependsOn: [], maxAttempts: 2,
      outputs: (c) => [scriptMd(c.slug), scenesJson(c.slug)],
      run: async (c) => {
        const r = await runAgent({
          rolePromptFile: paths.authorMd,
          model: MODELS.author, maxTurns: BUDGETS.author.maxTurns,
          allowedTools: ['WebSearch', 'WebFetch', 'Read', 'Write'],
          userPrompt:
`Topic for the explainer video: "${c.topic}"
slug: ${c.slug}

Write the storyboard now. Produce exactly two files:
1. ${rel(scriptMd(c.slug))} — the full beat-by-beat script (Blueprint + storyboard table + implementation strategy).
2. ${rel(scenesJson(c.slug))} — a JSON contract: {"slug":"${c.slug}","scenes":["S1_...","S2_...", ...],"rationale":"<one paragraph on why THIS many scenes and roughly this length is what the idea needs>"}. The "scenes" array is the ordered Scene-class list (valid Python identifiers), one per beat/Act.

IMPORTANT — length is DYNAMIC. Ignore any fixed "~3 minute / 450 word" default. Choose the number of scenes and the runtime purely by what THIS idea needs to be explained at a 3Blue1Brown level — no shorter (don't rush the aha), no longer (don't pad). Justify the choice in "rationale".${feedback(c, 'author', 'storyboard_review')}`,
        });
        c.state.scenes = validateScenesContract(c.slug);
        log.dim(`  scenes: ${c.state.scenes.join(', ')}`);
        return { costUsd: r.costUsd };
      },
    },

    {
      id: 'art_director', kind: 'agent', dependsOn: ['author'], maxAttempts: 2,
      inputs: (c) => [scriptMd(c.slug)],
      outputs: (c) => [briefMd(c.slug)],
      run: async (c) => {
        const r = await runAgent({
          rolePromptFile: paths.artDirectorMd,
          model: MODELS.art_director, maxTurns: BUDGETS.art_director.maxTurns,
          allowedTools: ['Read', 'Write', 'WebSearch', 'WebFetch'],
          userPrompt:
`Read ${rel(scriptMd(c.slug))} and write the Art Director's Brief to ${rel(briefMd(c.slug))}.
Use the SAME Scene-class names as ${rel(scenesJson(c.slug))}.${feedback(c, 'art_director', 'storyboard_review')}`,
        });
        if (!existsSync(briefMd(c.slug))) throw new Error(`art director did not write ${rel(briefMd(c.slug))}`);
        return { costUsd: r.costUsd };
      },
    },

    {
      // The heavyweight gate: a critic scores script+brief vs the 3b1b bar and loops the
      // storyboard until it passes, BEFORE any animation is written.
      id: 'storyboard_review', kind: 'agent', dependsOn: ['author', 'art_director'],
      maxAttempts: 2, maxGateIterations: BUDGETS.storyboard_review.maxGateIterations,
      inputs: (c) => [scriptMd(c.slug), briefMd(c.slug)],
      outputs: (c) => [reviewMd(c.slug)],
      run: async (c) => {
        const r = await runAgent({
          rolePromptFile: paths.directorMd,
          systemExtra:
`You are now a ruthless STORYBOARD CRITIC. Judge the script and brief against the house STYLE.md bar: would this, as storyboarded, be publishable on 3Blue1Brown? Be specific and demanding — the script and animation choices matter most here, and fixing them now is far cheaper than after animation.`,
          model: MODELS.storyboard_review, maxTurns: BUDGETS.storyboard_review.maxTurns,
          allowedTools: ['Read', 'Write'],
          userPrompt:
`Critique the storyboard for "${c.topic}".
Read ${rel(scriptMd(c.slug))} and ${rel(briefMd(c.slug))}.
Write your verdict to ${rel(reviewMd(c.slug))}: a prose critique (clarity, the strength of the anchor and the "aha", pacing, whether every beat earns its place, visual readability) FOLLOWED BY a final fenced json block:
\`\`\`json
{"pass": <true|false>, "feedback": "<the most important changes, concrete>", "sendBackTo": ["author"|"art_director"]}
\`\`\`
Pass ONLY if you would genuinely put this on 3Blue1Brown. If not, set pass=false and name exactly what must change and who must change it.`,
        });
        if (!parseVerdict(reviewMd(c.slug))) throw new Error(`review verdict json missing/malformed in ${rel(reviewMd(c.slug))}`);
        return { costUsd: r.costUsd };
      },
      gate: async (c) => {
        const v = parseVerdict(reviewMd(c.slug)) || { pass: false, feedback: 'no verdict parsed' };
        const sendBackTo = (v.sendBackTo?.length ? v.sendBackTo : ['author', 'art_director']).filter((x) => ['author', 'art_director'].includes(x));
        return { pass: !!v.pass, feedback: v.feedback || '', sendBackTo };
      },
    },

    {
      id: 'narration', kind: 'agent', dependsOn: ['storyboard_review'], maxAttempts: 2,
      inputs: (c) => [scriptMd(c.slug)],
      outputs: (c) => readScenes(c.slug).map((s) => narrationTxt(c.slug, s)),
      run: async (c) => {
        const scenes = c.getScenes();
        const r = await runAgent({
          rolePromptFile: paths.authorMd,
          systemExtra: 'You are now writing ONLY the final narration text, one file per scene, spoken aloud (second person, short sentences). No stage directions, no markdown — just the words to be read.',
          model: MODELS.narration, maxTurns: BUDGETS.narration.maxTurns,
          allowedTools: ['Read', 'Write'],
          userPrompt:
`Read ${rel(scriptMd(c.slug))}. For each scene, write its voiceover to narration/${c.slug}/<SceneName>.txt — plain spoken text only.
Scenes (write one file each, exact names): ${scenes.join(', ')}.
Files: ${scenes.map((s) => rel(narrationTxt(c.slug, s))).join(', ')}`,
        });
        const missing = scenes.filter((s) => !existsSync(narrationTxt(c.slug, s)));
        if (missing.length) throw new Error(`narration missing for: ${missing.join(', ')}`);
        return { costUsd: r.costUsd };
      },
    },

    {
      id: 'implement', kind: 'agent', dependsOn: ['storyboard_review'], maxAttempts: 2,
      inputs: (c) => [scriptMd(c.slug), briefMd(c.slug)],
      outputs: (c) => [scenesPy(c.slug)],
      run: async (c) => {
        const scenes = c.getScenes();
        const r = await runAgent({
          rolePromptFile: paths.patternsMd,
          systemExtra: 'You are the Manim IMPLEMENTER. Turn the approved script + brief into ManimCE v0.20 code, following PATTERNS.md and the HISTORY.md lessons above. One Scene subclass per scene, exact names. Do not change the storyboard.',
          model: MODELS.implement, maxTurns: BUDGETS.implement.maxTurns,
          allowedTools: ['Read', 'Write', 'Edit', 'Bash', 'Glob'],
          userPrompt:
`Write ${rel(scenesPy(c.slug))} implementing these Scene classes (exact names, in order): ${scenes.join(', ')}.
Build from ${rel(scriptMd(c.slug))} and ${rel(briefMd(c.slug))}. You MAY render a scene to sanity-check layout with:
  ${rel(paths.renderSh)} -s ${rel(scenesPy(c.slug))} <SceneName> l
but the dedicated render/fix pass comes next — focus on faithful, readable code. Define exactly the classes listed, no more.`,
        });
        const py = existsSync(scenesPy(c.slug)) ? readFileSync(scenesPy(c.slug), 'utf8') : '';
        const missing = scenes.filter((s) => !new RegExp(`class\\s+${s}\\b`).test(py));
        if (missing.length) throw new Error(`scenes.py missing class defs for: ${missing.join(', ')}`);
        return { costUsd: r.costUsd };
      },
    },

    {
      // Self-correcting render loop: render → inspect thumbnail → fix .py → re-render,
      // per scene, bounded. Every fix becomes a HISTORY "Bugs & Fixes" entry.
      id: 'render_fix', kind: 'agent', dependsOn: ['implement'], maxAttempts: 1,
      inputs: (c) => [scenesPy(c.slug)],
      outputs: (c) => readScenes(c.slug).map((s) => renderedScene(c.slug, s, c.quality)),
      run: async (c) => {
        const scenes = c.getScenes();
        const py = scenesPy(c.slug);
        const perScene = ((c.state.stages.render_fix ||= {}).perScene ||= {});
        let cost = 0;
        for (const scene of scenes) {
          const st = (perScene[scene] ||= { status: 'pending', attempts: 0 });
          const out = renderedScene(c.slug, scene, c.quality);
          // Skip only if this scene's render is genuinely up to date with the code.
          // (status 'ok' alone is stale if scenes.py was edited since.)
          if (st.status === 'ok' && existsSync(out) && mtimeMs(out) >= mtimeMs(py)) continue;
          st.attempts = 0; // code changed (or not done): restart this scene's fix budget
          cost += await fixOneScene(c, scene, st);
        }
        const failed = scenes.filter((s) => perScene[s].status !== 'ok');
        if (failed.length) throw new Error(`render_fix could not resolve: ${failed.join(', ')}`);
        return { costUsd: cost };
      },
    },

    {
      id: 'narration_tts', kind: 'deterministic', dependsOn: ['narration'],
      inputs: (c) => readScenes(c.slug).map((s) => narrationTxt(c.slug, s)),
      outputs: (c) => readScenes(c.slug).map((s) => narrationWav(c.slug, s)),
      run: async (c) => {
        const r = await ttsBatch(narrationDir(c.slug), narrationWavDir(c.slug));
        if (!r.ok) throw new Error(`tts batch failed (code ${r.code}):\n${r.stderr.slice(-800)}`);
        const missing = c.getScenes().filter((s) => !existsSync(narrationWav(c.slug, s)));
        if (missing.length) throw new Error(`tts produced no wav for: ${missing.join(', ')}`);
      },
    },

    {
      id: 'mux', kind: 'deterministic', dependsOn: ['render_fix', 'narration_tts'],
      inputs: (c) => readScenes(c.slug).flatMap((s) => [renderedScene(c.slug, s, c.quality), narrationWav(c.slug, s)]),
      outputs: (c) => readScenes(c.slug).map((s) => muxedScene(s)),
      run: async (c) => {
        for (const s of c.getScenes()) {
          const r = await muxScene(renderedScene(c.slug, s, c.quality), narrationWav(c.slug, s), `${s}_n`);
          if (!r.ok) throw new Error(`mux failed for ${s} (code ${r.code})`);
        }
      },
    },

    {
      id: 'concat', kind: 'deterministic', dependsOn: ['mux'],
      inputs: (c) => readScenes(c.slug).map((s) => muxedScene(s)),
      outputs: (c) => [fullVideo(c.slug)],
      run: async (c) => {
        const r = await concatScenes(`${c.slug}_full`, c.getScenes().map((s) => `${s}_n`));
        if (!r.ok) throw new Error(`concat failed (code ${r.code}):\n${r.stderr.slice(-600)}`);
      },
    },

    {
      // Terminal verification gate: done only when it would pass on 3Blue1Brown.
      id: 'qa', kind: 'agent', dependsOn: ['concat'],
      maxAttempts: 2, maxGateIterations: BUDGETS.qa.maxGateIterations,
      inputs: (c) => [fullVideo(c.slug)],
      outputs: (c) => [qaMd(c.slug)],
      run: async (c) => {
        const scenes = c.getScenes();
        const sheets = scenes.map((s) => join(paths.skillDir, `${s}.sheet.png`));
        const r = await runAgent({
          rolePromptFile: paths.directorMd,
          systemExtra:
`You are the final QA gate. The bar is literal: would this video be publishable on 3Blue1Brown? Judge correctness, clarity, the strength of the "aha", pacing, and visual readability. You are shown each scene's CONTACT SHEET (frames across time, left to right, top to bottom) so you can assess motion, not just a frozen frame.

${VISUAL_CHECKLIST}`,
          model: MODELS.qa, maxTurns: BUDGETS.qa.maxTurns,
          allowedTools: ['Read', 'Bash'],
          userPrompt:
`Final QA for "${c.topic}". Inspect each scene's contact sheet: ${sheets.map(rel).join(', ')} (Read the PNGs). Run the checklist against every scene. Cross-check against ${rel(scriptMd(c.slug))} and ${rel(briefMd(c.slug))}.
Write ${rel(qaMd(c.slug))}: a per-scene assessment, then a final fenced json:
\`\`\`json
{"pass": <true|false>, "feedback": "<what to fix>", "sendBackTo": ["render_fix"|"storyboard_review"], "scenes": ["<scenes needing rework>"]}
\`\`\`
Also, if you learned something reusable, append one entry to ${rel(paths.historyMd)} (Conclusions or Best Practices). Pass ONLY if it is genuinely 3b1b-grade.`,
        });
        if (!parseVerdict(qaMd(c.slug))) throw new Error(`qa verdict json missing/malformed in ${rel(qaMd(c.slug))}`);
        return { costUsd: r.costUsd };
      },
      gate: async (c) => {
        const v = parseVerdict(qaMd(c.slug)) || { pass: false, feedback: 'no verdict parsed' };
        const allowed = ['render_fix', 'storyboard_review'];
        const sendBackTo = (v.sendBackTo?.length ? v.sendBackTo : ['render_fix']).filter((x) => allowed.includes(x));
        // If QA flags specific scenes, reset just those so render_fix redoes them.
        if (v.scenes?.length && c.state.stages.render_fix?.perScene) {
          for (const s of v.scenes) if (c.state.stages.render_fix.perScene[s]) c.state.stages.render_fix.perScene[s].status = 'pending';
        }
        return { pass: !!v.pass, feedback: v.feedback || '', sendBackTo };
      },
    },
  ];
}

// ── render_fix inner loop ────────────────────────────────────────────────────
async function fixOneScene(c, scene, st) {
  const maxAttempts = BUDGETS.render_fix.maxFixAttempts;
  let cost = 0;
  for (let attempt = (st.attempts || 0) + 1; attempt <= maxAttempts; attempt++) {
    st.attempts = attempt;
    const render = await renderScene(scenesPy(c.slug), scene, c.quality);

    if (!render.ok) {
      log.warn(`  ${scene}: render failed (attempt ${attempt}/${maxAttempts}) — handing the error to the fixer`);
      const r = await runAgent({
        rolePromptFile: paths.patternsMd,
        systemExtra: 'You fix a Manim scene that FAILED to render. Read the error, edit only this scene class in the .py to fix it, keep the storyboard intent. After fixing, briefly state the root cause and the fix.',
        model: MODELS.render_fix, maxTurns: BUDGETS.render_fix.maxTurns,
        allowedTools: ['Read', 'Edit', 'Bash'],
        userPrompt:
`Scene "${scene}" in ${rel(scenesPy(c.slug))} failed to render. The manim stderr (tail):\n\n${render.stderr.slice(-2500)}\n\nFix the cause in the .py. Do not change other scenes.`,
      });
      cost += r.costUsd;
      appendLesson({ type: 'bug', slug: c.slug, scene, title: `render failure fixed (attempt ${attempt})`, body: r.resultText.slice(0, 600) || 'fixed render failure' });
      continue; // re-render next iteration
    }

    // Rendered OK — judge MOTION across the whole scene via the contact sheet, not just
    // the final frame. Every scene reaches this check before it can be marked ok.
    const sheet = render.sheet || render.thumb;
    const r = await runAgent({
      rolePromptFile: paths.directorMd,
      systemExtra:
`You are the render JUDGE for one scene. You are shown a CONTACT SHEET: frames sampled across the whole scene in time order (left to right, top to bottom), so you can see the ANIMATION, not only the final frame. Judge it at the 3Blue1Brown bar. If anything is off, EDIT this scene's class in the .py to fix it, then report. End with a fenced json {"ok": <true|false>, "issues": ["..."]}.

${VISUAL_CHECKLIST}`,
      model: MODELS.render_fix, maxTurns: BUDGETS.render_fix.maxTurns,
      allowedTools: ['Read', 'Edit', 'Bash'],
      userPrompt:
`Judge scene "${scene}". Read the contact sheet (frames across time): ${rel(sheet)}${render.sheet && render.thumb ? `, and the final frame ${rel(render.thumb)}` : ''} (Read the PNG(s)). Cross-check ${rel(scriptMd(c.slug))} and ${rel(briefMd(c.slug))} for this scene.
Walk the checklist item by item. If every item is clean, end with \`\`\`json\n{"ok": true}\n\`\`\`. Otherwise edit only this scene's class in ${rel(scenesPy(c.slug))} to fix exactly what you found, then end with \`\`\`json\n{"ok": false, "issues": ["..."]}\n\`\`\``,
    });
    cost += r.costUsd;
    const verdict = (() => {
      const b = [...r.resultText.matchAll(/```json\s*([\s\S]*?)```/g)];
      try { return b.length ? JSON.parse(b.at(-1)[1]) : null; } catch { return null; }
    })();

    if (verdict?.ok) {
      st.status = 'ok';
      st.thumb = render.thumb;
      st.sheet = render.sheet;
      log.ok(`  ${scene}: passes (attempt ${attempt})`);
      return cost;
    }
    if (verdict?.issues?.length) {
      appendLesson({ type: 'bug', slug: c.slug, scene, title: `visual fix (attempt ${attempt})`, body: verdict.issues.join('; ').slice(0, 600) });
    }
    log.warn(`  ${scene}: judge requested changes (attempt ${attempt}/${maxAttempts})`);
  }
  st.status = 'max_attempts';
  return cost;
}
