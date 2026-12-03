#!/usr/bin/env python3
"""Sweep re-decode configurations against a retained WAV.

Runs the SAME audio through several Whisper passes (bare, hotwords-only,
initial_prompt-as-lever, small/large pools) to answer two questions:
  1. Is the audio recoverable at all?
  2. Does prompt/hotword SIZE or the initial_prompt-vs-hotwords lever matter
     for THIS recording?

Use this instead of hand-editing prompts each time. Ground truth lives in
`references/redecode-lab-2026-09.md`; the key finding is that `initial_prompt`
with a SMALL set is the strong lever and broad lists harm.

Run from the voice-stack workspace repo root:
  python3 scripts/010_sweep_redecode.py /path/to/recording.wav
  python3 scripts/010_sweep_redecode.py /path/to/recording.wav --slots "to the loop,and"
"""
import argparse
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)

GEN = (
    "This is a spoken music playback request. Preserve every named performer "
    "and relation word such as and, with, featuring, or feat."
)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("wav")
    ap.add_argument("--model", default="large-v3")
    ap.add_argument(
        "--slots",
        default="",
        help="comma-separated heard-artist slots to compose per-slot candidates for",
    )
    ap.add_argument(
        "--cap",
        type=int,
        default=16,
        help="dynamic pool cap to exercise (shows small-vs-broad)",
    )
    args = ap.parse_args()

    from plugins.voice_stack.engines.stt import FasterWhisperEngine
    from plugins.voice_stack import music

    stt = FasterWhisperEngine(model_size=args.model, device="auto", compute_type="int8")

    def run(label, hotwords=None, prompt=None):
        r = stt.transcribe_with_confidence(
            args.wav, language="en", hotwords=hotwords, initial_prompt=prompt
        )
        print(f"[{label}] conf={r.get('confidence'):.3f} text={r.get('text')!r}")

    run("bare (generic prompt)", None, GEN)

    # initial_prompt as the strong lever, small vs broad pool.
    pool = [n for n in music._build_music_redecode_hotwords(
        args.slots or "play to the new hands from my", cap=args.cap
    ).splitlines() if n]
    small = pool[:8]
    run(f"initial_prompt small({len(small)})", ", ".join(small), ", ".join(small) + ". " + GEN)
    if len(pool) > 8:
        run(f"initial_prompt broad({len(pool)})", ", ".join(pool), ", ".join(pool) + ". " + GEN)

    # Same small set via hotwords ONLY — proves initial_prompt is the strong lever.
    run(f"hotwords-only small({len(small)})", ", ".join(small), GEN)

    # Highlight the decisive question for this audio.
    print(f"\nPOOL used ({len(pool)}): {pool}")
    print("If initial_prompt-small recovers the names but bare does not -> audio is")
    print("recoverable; fix SIZE/lever. If NOTHING recovers them -> hard mishearing;")
    print("the safe decline is correct, stop tuning prompts (see references/).")


if __name__ == "__main__":
    main()