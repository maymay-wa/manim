# Why a chord is root + third + fifth — the harmonic series — script

**Topic:** Why the major triad (root, major third, perfect fifth) emerges naturally from a single vibrating string — the chord is literally hiding in the overtones, as harmonics 4 : 5 : 6.
**Target length:** ~3:00 (≈370–450 words narration @ 150 wpm)
**Intuition chosen:** A string pinned at both ends can only vibrate in whole-number standing-wave modes, so its overtones are *exact* integer multiples of the fundamental (1f, 2f, 3f, …). Name the note each harmonic lands on — using the single rule "double the frequency = up one octave" — and the series spells C, C, G, C, E, G. The distinct notes are root, fifth, third; harmonics 4:5:6 *are* the major chord. Chosen over a pure frequency-ratio / consonance-curve approach because the vibrating string is a concrete object we can watch split into modes, and the chord then *falls out* of counting — no appeal to "ratios sound nice" until the very end, where it becomes the reason.
**Palette:** the fundamental / **root** = BLUE; the **overtones / harmonic series** (the thing being explained) = YELLOW; the **chord / result** (the three notes 4:5:6) = GREEN; string, walls, axes, generic labels = white/grey.

**Scene classes (render order):**
1. `S1_Hook`
2. `S2_String`
3. `S3_Harmonics`
4. `S4_Ladder`
5. `S5_Triad`
6. `S6_Why`

---

## Storyboard

One row = one beat = one idea. One action per beat.

| #  | Scene class   | Narration (spoken) | On screen (visual) | Manim objects + verb | sec |
|----|---------------|--------------------|--------------------|----------------------|-----|
| 1  | S1_Hook       | "Play three notes at once — a root, a third, and a fifth — and your ear doesn't hear three things. It hears one stable chord." | Title `Why these three notes?` writes on top. Below, three short green note-marks stack on a mini staff, labelled root / third / fifth; a brace groups them as "one chord". | `Text` title + `Write`; 3×`Dot`/`Line` (GREEN) + `LaggedStart`; `Brace` + `MathTex` labels | 9 |
| 2  | S1_Hook       | "So why these three? The surprising answer is that this chord is hiding inside a single plucked string." | The chord shrinks to the corner; a string graphic fades in center as the focus shifts. | `VGroup.animate` (shrink to corner); `Line`(string) + `FadeIn` | 6 |
| 3  | S1_Hook       | *(pause — let the question land)* | Hold. | `self.wait(1)` | 1 |
| 4  | S2_String     | "Pluck a string pinned at both ends, and it springs into its simplest shape: one smooth arch, swinging up and down." | A grey string between two wall-ticks; it bows into a single sine arch oscillating up/down (blue). Length brace `L` below. | wall `Line`×2; `always_redraw` standing wave n=1 (BLUE) driven by time `ValueTracker`; `Brace`+`MathTex("L")` | 9 |
| 5  | S2_String     | "That motion is the lowest, strongest note you hear — the fundamental. Call it the root." | Label `f` (frequency) writes by the arch; subtitle `fundamental = root` in blue. | `MathTex("f")`(BLUE) + `Write`; `Text` sub | 6 |
| 6  | S2_String     | *(pause)* | Hold the vibrating fundamental. | `self.wait(1)` | 1 |
| 7  | S3_Harmonics  | "But a real string never moves in just one shape. At the same time it vibrates in halves, in thirds, in quarters, and more — each section faster than the last." | Fundamental shrinks to a row at top. Below it, modes n=2,3,4 appear stacked, each a standing wave with n arches, oscillating n× faster (yellow). | 3×`always_redraw` standing waves n=2..4 (YELLOW), phase = n·t; `LaggedStart(Create)` | 11 |
| 8  | S3_Harmonics  | "Because the ends are pinned, only these whole-number patterns fit — so their frequencies are exact multiples of the fundamental: two times, three, four, five, six." | A column of labels writes beside the modes: `f, 2f, 3f, 4f, 5f, 6f`. (extend stack to n=5,6 as small rows.) | `VGroup(MathTex×6)` `f`(BLUE) + `2f..6f`(YELLOW) + `LaggedStart(Write)` | 10 |
| 9  | S3_Harmonics  | "These are the overtones — and a plucked string sounds them all at once." | All the mode rows pulse once together (they're simultaneous). | `LaggedStart(Indicate)` over the modes, tiny lag | 5 |
| 10 | S3_Harmonics  | *(pause)* | Hold the labelled stack. | `self.wait(1)` | 1 |
| 11 | S4_Ladder     | "Now stack those frequencies up and ask: what note is each one?" | Modes collapse into a vertical frequency ladder: 6 rungs at heights ∝ 1..6, labelled `f`…`6f`. A piano keyboard slides in along the bottom. | `Transform` modes→ladder rungs (`Line`s); `make_keyboard()` VGroup + `FadeIn` | 8 |
| 12 | S4_Ladder     | "Here's the one rule we need: doubling a frequency raises it exactly one octave — the same note, higher up." | Arrows link `f`→`2f`→`4f`; each labelled `×2 = octave`. Rungs 1,2,4 flash blue; on the keyboard the same key (C) lights up in three octaves. | `Arrow`×2 + `MathTex("×2")`; `Indicate`(rungs 1,2,4, BLUE); keyboard C-keys → BLUE | 11 |
| 13 | S4_Ladder     | "So harmonic two is just the root again. But harmonic three lands somewhere new — a fifth above." | Rung 3 highlights yellow; its keyboard key (G) lights up, labelled `G — the fifth`. | `Indicate`(rung 3); key G → YELLOW; `MathTex("G")` + `Write` | 8 |
| 14 | S4_Ladder     | "Harmonic four is the root once more. Harmonic five brings another brand-new note — a major third. And six circles back to that fifth." | Rungs 5 (→ key E, "the third") and 6 (→ G) light in turn. Final keyboard state: C C G C E G named above their rungs. | `Indicate`(rungs 5,6); keys E,G light; `MathTex("E"),("G")` + `Write` | 11 |
| 15 | S4_Ladder     | *(pause — the whole series is named)* | Hold ladder + lit keyboard. | `self.wait(1)` | 1 |
| 16 | S5_Triad      | "Look at what the string spelled out on its own. Throw away the repeated octaves…" | Octave-duplicate rungs/keys (the extra C's) dim and fade. | `FadeOut`/dim duplicate C rungs+keys | 7 |
| 17 | S5_Triad      | "…and exactly three notes remain: the root, the major third, and the perfect fifth." | Three notes C, E, G remain, glowing green on the keyboard; labels `root / third / fifth` (GREEN). | keys C,E,G → GREEN + `Indicate`; `MathTex` labels (GREEN) + `Write` | 9 |
| 18 | S5_Triad      | "Their frequencies fall in the simple ratio four to five to six." | Center: `4 : 5 : 6` writes large; tied by lines to the C,E,G keys. | `MathTex("4","\\;:\\;","5","\\;:\\;","6")`(GREEN) + `Write`; connector `Line`s | 9 |
| 19 | S5_Triad      | "We didn't invent that chord — it's already living in the overtones of one vibrating string." | `4:5:6` and the three keys `Circumscribe` together; caption `the major chord`. | `Circumscribe`(GREEN); `Text` caption | 6 |
| 20 | S5_Triad      | *(pause — let the result sit)* | Hold the green triad + ratio. | `self.wait(1.2)` | 1 |
| 21 | S6_Why        | "And this is why the chord sounds so settled." | Two short overtone ladders side by side: root (BLUE) and fifth (its fundamental at 3f of the root), drawn as tick stacks. | 2×`VGroup(Line ticks)`; `Create` | 7 |
| 22 | S6_Why        | "Each note's overtones already overlap — simple ratios, shared vibrations, nothing clashing." | Dashed lines connect coinciding ticks across the two ladders; the shared rungs flash green. | matching `DashedLine`s + `Indicate`(GREEN) | 9 |
| 23 | S6_Why        | "The string hands you the harmonic series for free, and the first fresh notes it offers are the fifth and the third." | Recall thumbnail: a small string with its 4:5:6 rungs highlighted; arrow to the green chord. | `VGroup` mini-string+rungs + `FadeIn`; `Arrow`(GREEN) | 8 |
| 24 | S6_Why        | "Stack them onto the root, and the chord was there all along." | Final card: `root : third : fifth = 4 : 5 : 6` (GREEN) center, with C-E-G keys glowing beneath. | `MathTex` final (GREEN) + `Write`; `Circumscribe` | 7 |
| 25 | S6_Why        | *(pause — end card, slow fade)* | Hold, then fade to black. | `self.wait(1.5)` + `FadeOut(all)` | 2 |

**Section time check:**
Hook (S1) 16s · String (S2) 16s · Harmonics (S3) 27s · Ladder (S4) 39s · Triad (S5) 32s · Why/Recap (S6) 33s · **total ≈ 2:43 of event time**, padded toward ~3:00 by generous `run_time` on the wave + cascade beats (4, 7, 11, 14) and the scripted waits.

---

## Narration (full, for read-aloud timing)

> Read aloud at ~150 wpm. ~375 words ≈ 2:30 of speech; visual waits + slow transforms carry it to ~3:00.

Play three notes at once — a root, a third, and a fifth — and your ear doesn't hear three things. It hears one stable chord. So why these three? The surprising answer is that this chord is hiding inside a single plucked string.

Pluck a string pinned at both ends, and it springs into its simplest shape: one smooth arch, swinging up and down. That motion is the lowest, strongest note you hear — the fundamental. Call it the root.

But a real string never moves in just one shape. At the same time it vibrates in halves, in thirds, in quarters, and more — each section faster than the last. Because the ends are pinned, only these whole-number patterns fit, so their frequencies are exact multiples of the fundamental: two times, three, four, five, six. These are the overtones, and a plucked string sounds them all at once.

Now stack those frequencies up and ask: what note is each one? Here's the one rule we need — doubling a frequency raises it exactly one octave, the same note higher up. So harmonic two is just the root again. But harmonic three lands somewhere new — a fifth above. Harmonic four is the root once more. Harmonic five brings another brand-new note — a major third. And six circles back to that fifth.

Look at what the string spelled out on its own. Throw away the repeated octaves, and exactly three notes remain: the root, the major third, and the perfect fifth. Their frequencies fall in the simple ratio four to five to six. We didn't invent that chord — it's already living in the overtones of one vibrating string.

And this is why the chord sounds so settled. Each note's overtones already overlap — simple ratios, shared vibrations, nothing clashing. The string hands you the harmonic series for free, and the first fresh notes it offers are the fifth and the third. Stack them onto the root, and the chord was there all along.

## Implementation notes

- **The physics must be exact.** A string fixed at both ends has standing-wave modes with wavelength `2L/n` and frequency `n·f` (`n = 1,2,3,…`). Mode `n` is `sin(nπx/L)`, oscillating in time as `cos(ω_n t)` with `ω_n = n·ω_1`. Drive ONE time `ValueTracker` and let each mode use phase `n·t` so higher harmonics visibly vibrate faster (this is the load-bearing visual that "overtones are integer multiples").
- **Note mapping (just intonation, the whole point):** harmonic 1→root (C), 2→root+8ve (C), 3→fifth (G), 4→root+2·8ve (C), 5→major third (E), 6→fifth (G), 7→the first "outsider" (a flat seventh) — stop at 6 so the series gives *exactly* the major triad and nothing else. The triad ratio root:third:fifth = 4:5:6; intervals octave 2:1, fifth 3:2, major third 5:4.
- **Keyboard helper.** Write a module-level `make_keyboard(...)` returning `(group, white_keys, black_keys, key_by_name)` so S4/S5/S6 can light keys by note name across octaves. Black keys sit after C,D,F,G,A (not E,B) — get the gaps right. Highlight = `set_fill`. Keep it ~2 octaves so C,E,G appear clearly.
- **Palette is load-bearing.** BLUE = root/fundamental (rungs 1,2,4 and all the duplicate C's), YELLOW = the overtone series, GREEN = the three chord tones + the 4:5:6 result. Do NOT recolor mid-video; the green only appears once we've earned the chord.
- **Reusable standing-wave helper.** `standing_wave(n, t, amp, y0, xL, xR, color)` returning a `FunctionGraph` of `y0 + amp·sin(nπ(x-xL)/(xR-xL))·cos(n·t)`; wrap in `always_redraw(lambda: standing_wave(n, t.get_value(), …))`. End each scene's animated waves by stopping the tracker (or just let the final frame sit) so the `.thumb.png` isn't mid-blur.
- **Timing.** Event time ≈ 2:43; add `run_time≈2.5` to the wave plucks and the mode/keyboard cascades and keep every scripted `self.wait`. Target rendered total ~2:55–3:05. If short, lengthen post-reveal waits rather than adding beats.
- **No `[SORA]` b-roll** — everything is pure Manim geometry. (We do not synthesize audio tones; sound is represented visually via the waves, the frequency ladder, and the keyboard.)
- **Render the fiddly scenes first in isolation:** S3 (overlapping oscillating modes) and S4 (ladder + keyboard) are the highest-risk; get their stills right with `render.sh -s` before doing the full videos.
