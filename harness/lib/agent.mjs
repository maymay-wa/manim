// agent.mjs — wraps the Claude Agent SDK query() for one subagent run. Injects the
// house style (STYLE.md) + the learning ledger (HISTORY.md) + the role prompt as the
// system prompt, restricts tools, and captures the final text and cost.
//
// The SDK is imported lazily so the deterministic half of the harness (and its unit
// tests) runs without the dependency installed.
import { readFileSync, existsSync } from 'node:fs';
import { paths } from './config.mjs';
import { logEvent } from './log.mjs';

const readIf = (p) => (existsSync(p) ? readFileSync(p, 'utf8') : '');

/** STYLE + HISTORY + role prompt (+ any per-call extra), the read-before-work contract. */
export function buildSystemPrompt(rolePromptFile, extra = '') {
  return [readIf(paths.styleMd), readIf(paths.historyMd), readIf(rolePromptFile), extra]
    .filter(Boolean)
    .join('\n\n---\n\n');
}

/**
 * Run one agent to completion.
 * @returns {Promise<{resultText:string, costUsd:number, usage:any, sessionId:string, subtype:string}>}
 */
export async function runAgent({
  rolePromptFile, systemExtra = '', userPrompt, allowedTools, model, maxTurns = 40, cwd = paths.repoRoot,
}) {
  const { query } = await import('@anthropic-ai/claude-agent-sdk');
  const systemPrompt = buildSystemPrompt(rolePromptFile, systemExtra);

  const response = query({
    prompt: userPrompt,
    options: {
      systemPrompt,
      allowedTools,
      model,
      maxTurns,
      cwd,
      permissionMode: 'bypassPermissions', // non-interactive automation
      settingSources: [],                  // don't auto-load project CLAUDE.md into the subagent
    },
  });

  let resultText = '', assistantText = '', costUsd = 0, usage, sessionId, subtype, isError = false;
  for await (const m of response) {
    if (m.type === 'assistant') {
      for (const block of m.message?.content || []) if (block.type === 'text') assistantText += block.text;
    } else if (m.type === 'result') {
      subtype = m.subtype;
      isError = m.is_error;
      resultText = m.result ?? assistantText;
      costUsd = m.total_cost_usd || 0;
      usage = m.usage;
      sessionId = m.session_id;
    }
  }

  logEvent({ kind: 'agent', model, subtype, costUsd, sessionId });
  if (isError || (subtype && subtype !== 'success')) {
    throw new Error(`agent run ended with subtype="${subtype}"${isError ? ' (is_error)' : ''}`);
  }
  return { resultText, costUsd, usage, sessionId, subtype };
}
