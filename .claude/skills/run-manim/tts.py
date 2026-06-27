#!/usr/bin/env python
"""tts.py — narration via Resemble AI's Chatterbox TTS.

Generates a wav from text, chunking by sentence (Chatterbox caps at ~40s/call)
and joining the chunks with short silences. Run with the TTS venv:

    .venv-tts/bin/python .claude/skills/run-manim/tts.py out.wav --text "Hello."
    .venv-tts/bin/python .claude/skills/run-manim/tts.py out.wav --file narration.txt

First run downloads the model weights (~1GB) from HuggingFace. Device auto-picks
mps (Apple Silicon) > cuda > cpu; override with CHATTERBOX_DEVICE=cpu.
"""
import argparse
import os
import re
import sys

import torch
import torchaudio as ta
from chatterbox.tts import ChatterboxTTS


def pick_device():
    d = os.environ.get("CHATTERBOX_DEVICE")
    if d:
        return d
    if torch.backends.mps.is_available():
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


def split_sentences(text):
    text = " ".join(text.split())
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if p.strip()]


def deepen(wav, sr, semitones):
    """Pitch-shift a waveform down by `semitones` to give a deeper, manlier
    timbre. Negative = lower. Done on CPU (PitchShift is flaky on mps)."""
    if not semitones:
        return wav
    shifter = ta.transforms.PitchShift(sr, n_steps=semitones)
    with torch.no_grad():
        return shifter(wav.cpu()).detach()


def synth(model, text, out, exaggeration, cfg, audio_prompt=None, pitch=0.0):
    """Generate one wav from text, chunked by sentence and joined with silence.

    If audio_prompt is given (path to a reference clip), Chatterbox clones that
    voice (zero-shot) instead of using its default speaker. `pitch` shifts the
    final audio by that many semitones (negative = deeper/manlier).
    """
    sr = model.sr
    gap = torch.zeros(1, int(sr * 0.35))
    gkw = {"audio_prompt_path": audio_prompt} if audio_prompt else {}
    pieces = []
    for i, s in enumerate(split_sentences(text), 1):
        print(f"[tts]   sent {i}: {s[:60]}")
        wav = model.generate(s, exaggeration=exaggeration, cfg_weight=cfg, **gkw)
        pieces.append(wav.detach().cpu())
        pieces.append(gap)
    full = torch.cat(pieces, dim=1)
    full = deepen(full, sr, pitch)
    ta.save(out, full, sr)
    print(f"[tts] wrote {out}  ({full.shape[1] / sr:.1f}s @ {sr}Hz, pitch={pitch:+.1f})")


def load_model():
    dev = pick_device()
    print(f"[tts] device={dev}")
    if dev == "mps":
        os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")
    return ChatterboxTTS.from_pretrained(device=dev)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", help="output .wav path, OR 'batch'")
    ap.add_argument("rest", nargs="*",
                    help="for batch: <txt_dir> <wav_dir>")
    ap.add_argument("--text", help="text to speak")
    ap.add_argument("--file", help="read text from this file")
    ap.add_argument("--exaggeration", type=float, default=0.5,
                    help="emotion/intensity (0.3 calm narration .. 0.8 lively)")
    ap.add_argument("--cfg", type=float, default=0.5,
                    help="cfg_weight; lower = slower, more deliberate pacing")
    ap.add_argument("--audio-prompt", default=None,
                    help="reference voice clip to clone (zero-shot)")
    ap.add_argument("--pitch", type=float, default=-4.0,
                    help="semitone shift of final audio; negative = deeper/"
                         "manlier voice (default -4)")
    args = ap.parse_args()

    # batch mode: load the model ONCE, render every .txt in a dir to <name>.wav
    if args.out == "batch":
        txt_dir, wav_dir = args.rest[0], args.rest[1]
        os.makedirs(wav_dir, exist_ok=True)
        model = load_model()
        for name in sorted(os.listdir(txt_dir)):
            if not name.endswith(".txt"):
                continue
            text = open(os.path.join(txt_dir, name)).read()
            out = os.path.join(wav_dir, name[:-4] + ".wav")
            print(f"[tts] {name} -> {out}")
            synth(model, text, out, args.exaggeration, args.cfg,
                  args.audio_prompt, args.pitch)
        return

    text = args.text if args.text else open(args.file).read()
    if not text.strip():
        sys.exit("no text given")
    synth(load_model(), text, args.out, args.exaggeration, args.cfg,
          args.audio_prompt, args.pitch)


if __name__ == "__main__":
    main()
