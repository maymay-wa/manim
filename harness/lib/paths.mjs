// paths.mjs — canonical artifact paths per video slug. One place that knows where
// every file lives, so stages stay free of string-joining and the layout is a contract.
import { join } from 'node:path';
import { paths } from './config.mjs';

const R = paths.repoRoot;
export const repoRoot = R;

// Storyboard + code artifacts (all under scenes/).
export const scriptMd = (slug) => join(R, 'scenes', `${slug}.script.md`);
export const scenesJson = (slug) => join(R, 'scenes', `${slug}.scenes.json`);
export const briefMd = (slug) => join(R, 'scenes', `${slug}.brief.md`);
export const reviewMd = (slug) => join(R, 'scenes', `${slug}.review.md`);
export const scenesPy = (slug) => join(R, 'scenes', `${slug}.py`);
export const qaMd = (slug) => join(R, 'scenes', `${slug}.qa.md`);

// Narration is namespaced per slug so scene names never collide across videos.
export const narrationDir = (slug) => join(R, 'narration', slug);
export const narrationTxt = (slug, scene) => join(narrationDir(slug), `${scene}.txt`);
export const narrationWavDir = (slug) => join(narrationDir(slug), 'wav');
export const narrationWav = (slug, scene) => join(narrationWavDir(slug), `${scene}.wav`);

// Rendered media.
export const fullVideo = (slug) => join(R, 'media', 'videos', `${slug}_full.mp4`);
export const muxedScene = (scene) => join(R, 'media', 'videos', `${scene}_n.mp4`);

export const stateFile = (slug) => join(paths.stateDir, `${slug}.json`);

// Make relative-to-repo display paths for logs (clickable in editors).
export const rel = (p) => (p.startsWith(R) ? p.slice(R.length + 1) : p);
