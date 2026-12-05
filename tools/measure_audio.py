#!/usr/bin/env python3
"""Measure a reference render for a prompt doc's "Measured from the reference render" block.

Usage:
    uv run tools/measure_audio.py <file.wav> [<file.wav> ...] [--window SECONDS] [--json]

Uses librosa with its defaults (22,050 Hz, hop 512), the same settings that produced
the measurements in the existing Sophia docs, so new numbers are comparable with old ones.
Tempos therefore fall on librosa's grid: 60 * 22050 / 512 / n BPM (… 136.0, 129.2, 123.0 …).

Reports:
  duration, native sample rate, peak (linear and dBFS), tuning offset from A440 in cents
  (librosa's estimator is good to about ±3 cents and reads an in-tune tone as +1),
  tempo by two methods (beat tracker and onset-autocorrelation) and whether they agree,
  beat-grid CV (spread of beat-to-beat intervals; low = programmed/quantised),
  key estimate (Krumhansl-Kessler profiles on the harmonic layer) with runner-up,
  onset density, percussive share of energy, mean RMS level, spectral flatness and centroid.
With --window N it also reports level, tempo, onset density, percussive share and
centroid per N-second window, for tracing a song's arc.

Measurements are for checking renders, never for the style field (AGENTS.md).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

import numpy as np

SR = 22050
HOP = 512
PITCHES = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]
# Krumhansl-Kessler key profiles.
MAJOR = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MINOR = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
AGREE_TOLERANCE = 0.02  # tempos within 2% count as agreeing


@dataclass
class Window:
    start: float
    end: float
    rms_db: float
    tempo: float
    onsets_per_sec: float
    percussive_share: float
    centroid_hz: float


@dataclass
class Measurement:
    file: str
    duration: float
    native_sr: int
    peak: float
    peak_dbfs: float
    tuning_cents: float
    tempo_beat: float
    tempo_onset: float
    tempo_agreement: str
    beat_grid_cv: float | None
    key: str
    key_score: float
    key_runner_up: str
    key_runner_up_score: float
    onsets_per_sec: float
    percussive_share: float
    rms_db: float
    flatness: float
    centroid_hz: float
    windows: list[Window] = field(default_factory=list)


# --- pure helpers (tested directly) -------------------------------------------

def to_dbfs(x: float) -> float:
    return 20 * math.log10(x) if x > 0 else float("-inf")


def tempo_grid(n: int) -> float:
    """The n-th tempo librosa can report at the default sample rate and hop."""
    return 60 * SR / HOP / n


def tempo_agreement(a: float, b: float) -> str:
    """'agree', 'double/half' (octave ambiguity) or 'disagree'."""
    if a <= 0 or b <= 0:
        return "disagree"
    if abs(a - b) / max(a, b) <= AGREE_TOLERANCE:
        return "agree"
    for ratio in (2.0, 0.5, 1.5, 2 / 3):
        if abs(a / b - ratio) / ratio <= AGREE_TOLERANCE:
            return "double/half" if ratio in (2.0, 0.5) else "3:2"
    return "disagree"


def grid_cv(beat_times: np.ndarray) -> float | None:
    """Coefficient of variation of inter-beat intervals; None with fewer than 3 beats."""
    if len(beat_times) < 3:
        return None
    ibi = np.diff(beat_times)
    return float(np.std(ibi) / np.mean(ibi))


def estimate_key(chroma_mean: np.ndarray) -> list[tuple[str, float]]:
    """All 24 keys ranked by correlation with the Krumhansl-Kessler profiles.

    Audio with no pitched content (flat chroma) has no key: returns two ("n/a", 0.0) entries.
    """
    if not np.all(np.isfinite(chroma_mean)) or np.std(chroma_mean) == 0:
        return [("n/a", 0.0), ("n/a", 0.0)]
    scores = []
    for tonic in range(12):
        for name, profile in (("major", MAJOR), ("minor", MINOR)):
            r = float(np.corrcoef(chroma_mean, np.roll(profile, tonic))[0, 1])
            scores.append((f"{PITCHES[tonic]} {name}", r))
    return sorted(scores, key=lambda s: s[1], reverse=True)


def mmss(seconds: float) -> str:
    m, s = divmod(int(round(seconds)), 60)
    return f"{m}:{s:02d}"


# --- measurement --------------------------------------------------------------

def _scalar(x) -> float:
    return float(np.atleast_1d(x)[0])


def _segment_features(y: np.ndarray, sr: int) -> dict:
    import librosa

    oenv = librosa.onset.onset_strength(y=y, sr=sr, hop_length=HOP)
    onsets = librosa.onset.onset_detect(onset_envelope=oenv, sr=sr, hop_length=HOP)
    harm, perc = librosa.effects.hpss(y)
    e_h, e_p = float(np.sum(harm ** 2)), float(np.sum(perc ** 2))
    rms = librosa.feature.rms(y=y, hop_length=HOP)[0]
    dur = len(y) / sr
    return {
        "oenv": oenv,
        "harm": harm,
        "tempo": _scalar(librosa.feature.tempo(onset_envelope=oenv, sr=sr, hop_length=HOP)),
        "onsets_per_sec": len(onsets) / dur if dur else 0.0,
        "percussive_share": e_p / (e_h + e_p) if (e_h + e_p) else 0.0,
        "rms_db": to_dbfs(float(np.sqrt(np.mean(rms ** 2)))),
        "centroid_hz": float(np.mean(librosa.feature.spectral_centroid(y=y, sr=sr, hop_length=HOP))),
    }


def measure(path: str | Path, window: float | None = None) -> Measurement:
    import librosa
    import soundfile as sf

    path = Path(path)
    native, native_sr = sf.read(str(path), always_2d=True)
    peak = float(np.max(np.abs(native))) if native.size else 0.0

    y, sr = librosa.load(str(path), sr=SR, mono=True)
    duration = len(y) / sr
    seg = _segment_features(y, sr)

    tempo_beat, beats = librosa.beat.beat_track(onset_envelope=seg["oenv"], sr=sr, hop_length=HOP)
    tempo_beat = _scalar(tempo_beat)
    beat_times = librosa.frames_to_time(beats, sr=sr, hop_length=HOP)

    chroma = librosa.feature.chroma_cqt(y=seg["harm"], sr=sr, hop_length=HOP)
    ranked = estimate_key(np.mean(chroma, axis=1))

    m = Measurement(
        file=path.name,
        duration=duration,
        native_sr=int(native_sr),
        peak=peak,
        peak_dbfs=to_dbfs(peak),
        tuning_cents=float(librosa.estimate_tuning(y=y, sr=sr)) * 100,
        tempo_beat=tempo_beat,
        tempo_onset=seg["tempo"],
        tempo_agreement=tempo_agreement(tempo_beat, seg["tempo"]),
        beat_grid_cv=grid_cv(beat_times),
        key=ranked[0][0],
        key_score=ranked[0][1],
        key_runner_up=ranked[1][0],
        key_runner_up_score=ranked[1][1],
        onsets_per_sec=seg["onsets_per_sec"],
        percussive_share=seg["percussive_share"],
        rms_db=seg["rms_db"],
        flatness=float(np.mean(librosa.feature.spectral_flatness(y=y, hop_length=HOP))),
        centroid_hz=seg["centroid_hz"],
    )

    if window:
        step = int(window * sr)
        for start in range(0, len(y), step):
            chunk = y[start:start + step]
            if len(chunk) < sr * 2:  # too short to say anything about tempo
                break
            w = _segment_features(chunk, sr)
            m.windows.append(Window(
                start=start / sr, end=(start + len(chunk)) / sr, rms_db=w["rms_db"],
                tempo=w["tempo"], onsets_per_sec=w["onsets_per_sec"],
                percussive_share=w["percussive_share"], centroid_hz=w["centroid_hz"]))
    return m


# --- output -------------------------------------------------------------------

def to_markdown(m: Measurement) -> str:
    cv = "n/a (too few beats)" if m.beat_grid_cv is None else f"{m.beat_grid_cv:.1%}"
    lines = [
        f"`refs/{m.file}` — {mmss(m.duration)}, tuning **{m.tuning_cents:+.1f} cents**, "
        f"peak **{m.peak:.2f}** (about {m.peak_dbfs:.1f} dBFS), {m.native_sr:,} Hz. "
        "Tuning is good to about ±3 cents",
        "",
        "| | Measured | Note |",
        "|---|---|---|",
        f"| Tempo | **{m.tempo_beat:.1f} BPM** | beat tracker; onset autocorrelation "
        f"{m.tempo_onset:.1f} ({m.tempo_agreement}) |",
        f"| Beat-grid CV | {cv} | under ~3% reads as programmed / quantised |",
        f"| Key | {m.key} | score {m.key_score:.2f}; runner-up {m.key_runner_up} "
        f"({m.key_runner_up_score:.2f}). Verify by ear when close |",
        f"| Onset density | {m.onsets_per_sec:.2f} / sec | |",
        f"| Percussive share | {m.percussive_share:.0%} | of energy, after HPSS |",
        f"| Level | {m.rms_db:.1f} dB RMS | whole track |",
        f"| Spectral flatness | {m.flatness:.3f} | 0 = tonal, 1 = noise-like |",
        f"| Spectral centroid | {m.centroid_hz:,.0f} Hz | brightness |",
        "",
        "Measured with `tools/measure_audio.py` (librosa defaults: 22,050 Hz, hop 512).",
    ]
    if m.windows:
        lines += ["", "| Window | Level dB | Tempo | Onsets/sec | Percussive | Centroid Hz |",
                  "|---|---|---|---|---|---|"]
        for w in m.windows:
            lines.append(f"| {mmss(w.start)}–{mmss(w.end)} | {w.rms_db:.1f} | {w.tempo:.1f} | "
                         f"{w.onsets_per_sec:.2f} | {w.percussive_share:.0%} | {w.centroid_hz:,.0f} |")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--window", type=float, help="also measure per N-second window")
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    args = ap.parse_args(argv)

    status = 0
    out = []
    for f in args.files:
        if not Path(f).is_file():
            print(f"error: no such file: {f}", file=sys.stderr)
            status = 1
            continue
        m = measure(f, args.window)
        out.append(asdict(m) if args.json else to_markdown(m))
    if args.json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        print("\n\n".join(out))
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
