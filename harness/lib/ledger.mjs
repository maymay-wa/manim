// ledger.mjs — the self-improving HISTORY.md. Read before every agent stage (via
// agent.mjs) and appended to as the harness learns. Entries are validated and written
// atomically so looping/concurrent writers never clobber the file.
import { readFileSync, writeFileSync, renameSync, existsSync } from 'node:fs';
import { paths } from './config.mjs';
import { logEvent } from './log.mjs';

export function readHistory(file = paths.historyMd) {
  return existsSync(file) ? readFileSync(file, 'utf8') : '';
}

const SECTIONS = {
  bug: '## Bugs & Fixes',
  conclusion: '## Conclusions',
  practice: '## Best Practices — Animation / Design',
};

export const LESSON_TYPES = Object.keys(SECTIONS);

/**
 * Append one validated lesson into its section of HISTORY.md.
 * @param {{type:'bug'|'conclusion'|'practice', title:string, body:string, slug?:string, scene?:string}} lesson
 * @param {string} [file] target ledger (defaults to HISTORY.md; overridable for tests)
 * @returns {string} the rendered entry
 */
export function appendLesson({ type, slug, scene, title, body }, file = paths.historyMd) {
  if (!SECTIONS[type]) throw new Error(`unknown lesson type: ${type} (expected ${LESSON_TYPES.join('|')})`);
  if (!title || !String(title).trim()) throw new Error('lesson requires a title');
  if (!body || !String(body).trim()) throw new Error('lesson requires a body');

  const date = new Date().toISOString().slice(0, 10);
  const ctx = [slug && `slug:${slug}`, scene && `scene:${scene}`].filter(Boolean).join(' ');
  const indented = String(body).trim().replace(/\n/g, '\n  ');
  const entry = `\n- **${date} — ${String(title).trim()}**${ctx ? ` _(${ctx})_` : ''}\n  ${indented}\n`;

  let content = existsSync(file) ? readFileSync(file, 'utf8') : seedHistory();
  const header = SECTIONS[type];
  const idx = content.indexOf(header);
  if (idx === -1) {
    content = `${content.replace(/\s*$/, '')}\n\n${header}\n${entry}`;
  } else {
    const afterHeader = content.indexOf('\n', idx) + 1;
    content = content.slice(0, afterHeader) + entry + content.slice(afterHeader);
  }

  const tmp = `${file}.tmp`;
  writeFileSync(tmp, content);
  renameSync(tmp, file);
  logEvent({ kind: 'lesson', type, slug, scene, title });
  return entry;
}

function seedHistory() {
  return [
    '# HISTORY — the harness\'s learning ledger',
    '',
    'Read before every stage; appended to as the harness works. Newest entries first within each section.',
    '',
    SECTIONS.bug, '',
    SECTIONS.conclusion, '',
    SECTIONS.practice, '',
  ].join('\n');
}
