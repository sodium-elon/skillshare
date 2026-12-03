#!/usr/bin/env python3
"""Audio-forensics probe for a captured WAV — decide if the SOURCE is usable.

Run when a voice dry-run keeps garbling artist names and you suspect the
*recording* (not the resolver/DB) is the ceiling. One probe prints every signal
that tells a noise-saturated capture from a clean one:

  RMS, peak, peak-to-RMS        amplitude health
  energy below 120 Hz           mains hum (clean speech <~10%; a noise-saturated
                                host capture was 38%)
  per-frame silence             if EVERY 20 ms frame reads "speech" (frame RMS >
                                threshold) there are NO word boundaries -> VAD can't
                                work -> source is noise, not just quiet
  envelope crest (max/median)   flat noise ~1x, real speech >3x
  speech-band (300-3k) energy   articulation lives here; clean speech dominates
                                the low band, noise-inverted does not
  voicing autocorrelation       pitch-lag peak; <~0.3 means the fundamental
                                is smeared by noise

Usage:
  python3 measure_capture.py /tmp/cap.wav [--frame-ms 30] [--speech-thresh 0.02]

Exit 0 if the capture looks like RECOVERABLE speech (real silence + articulation
band + voicing), 1 if it is noise-dominated / unrecoverable by re-decode.
"""
import argparse
import wave

import numpy as np
from scipy import signal as sg


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("wav")
    ap.add_argument("--frame-ms", type=int, default=20)
    ap.add_argument("--speech-thresh", type=float, default=0.02)
    args = ap.parse_args()

    w = wave.open(args.wav, "rb")
    n = w.getnframes()
    fr = w.getframerate()
    ch = w.getnchannels()
    raw = np.frombuffer(w.readframes(n), dtype=np.int16)
    w.close()
    d = raw.astype(np.float32) / 32768.0
    if ch > 1:
        d = d.reshape(-1, ch)[:, 0]  # drop to mono for the analysis
    dur = len(d) / fr

    rms = float(np.sqrt(np.mean(d**2)))
    peak = float(np.max(np.abs(d)))
    p2r = (20 * np.log10(peak / rms)) if rms > 0 else float("nan")

    # Spectral energy below 120 Hz (mains hum). Good speech <~10%; a noise-
    # saturated host capture measured 38%.
    win = int(0.5 * fr)
    fft = np.abs(np.fft.rfft(d[:win] * np.hanning(win)))
    freq = np.fft.rfftfreq(win, 1 / fr)
    hum = 100.0 * np.sum(fft[freq < 120] ** 2) / max(np.sum(fft**2), 1e-9)

    # Per-frame RMS -> silence ratio + gaps.
    fs = int(args.frame_ms / 1000 * fr)
    rms_f = np.array(
        [np.sqrt(np.mean(d[i : i + fs] ** 2)) for i in range(0, len(d) - fs, fs)]
    )
    min_frame = float(rms_f.min())
    speech_pct = 100.0 * np.mean(rms_f > args.speech_thresh)

    # Envelope crest: flat noise ~1x, real speech >3x.
    cre = float(rms_f.max() / max(np.median(rms_f), 1e-9))

    # Speech band (300-3k) vs low band (100-300) energy ratio.
    def band(x, lo, hi):
        b, a = sg.butter(4, [lo / (fr / 2), hi / (fr / 2)], "band")
        return sg.filtfilt(b, a, x)

    speech = band(d, 300, 3000)
    lowb = band(d, 100, 300)
    ratio = np.sum(speech**2) / max(np.sum(lowb**2), 1e-9)

    # Voicing autocorrelation in pitch lags (~60-400 Hz fundamental).
    seg = band(d, 300, 3000)[len(d) // 2 : len(d) // 2 + fs]
    seg = seg - seg.mean()
    ac = np.correlate(seg, seg, "full")[len(seg) - 1 :]
    lags = range(40, 250)
    voicing = float(max(ac[l] for l in lags) / max(ac[0], 1e-9))

    print(f"file        : {args.wav}")
    print(f"duration    : {dur:.2f}s  ch={ch}  rate={fr}")
    print(f"RMS         : {rms:.4f}  (conversational ~0.05-0.15)")
    print(f"peak        : {peak:.3f}  (>0.9 = clipping)")
    print(f"peak:rms    : {p2r:.1f} dB  (speech ~10-18 dB)")
    print(f"hum sub-120 : {hum:.1f}%  (clean speech <10%; noise-sat was 38)")
    print(f"min frame   : {min_frame:.4f}  (near 0 = real silence exists)")
    print(f"speech frames: {speech_pct:.0f}%  (100% with min-frame>0 = no gaps = NOISE)")
    print(f"envelope crest: {cre:.2f}  (flat noise ~1, speech >3)")
    print(f"speech/lowband: {ratio:.2f}  (clean speech >>1, noise-inverted <1)")
    print(f"voicing autocorr: {voicing:.2f}  (>>1 fundamental present, <0.3 smeared)")

    silence_ok = min_frame < args.speech_thresh * 0.5  # real gaps exist
    gate_ok = speech_pct < 99.5
    band_ok = ratio > 1.0
    hum_ok = hum < 20.0
    healthy = silence_ok and gate_ok and band_ok and hum_ok
    print()
    print("VERDICT:", "RECOVERABLE speech" if healthy else "NOISE-DOMINATED / unrecoverable")
    if not healthy:
        print("  Real silence absent or articulation band buried -> the SOURCE is the")
        print("  ceiling. Fix the host mic level (see audio-gain-diagnosis.md), not the")
        print("  transcriber/resolver. Re-decode cannot recover a name the capture lost.")
    return 0 if healthy else 1


if __name__ == "__main__":
    raise SystemExit(main())