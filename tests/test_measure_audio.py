"""Tests for tools/measure_audio.py, on generated signals (never refs/ audio).

Run: uv run pytest
"""
from __future__ import annotations

import json
import math

import numpy as np
import pytest
import soundfile as sf

import measure_audio as ma

NATIVE_SR = 44100


def write(tmp_path, name: str, y: np.ndarray, sr: int = NATIVE_SR):
    p = tmp_path / name
    sf.write(str(p), y.astype(np.float32), sr)
    return p


def sine(freq: float, seconds: float, amp: float = 0.5, sr: int = NATIVE_SR) -> np.ndarray:
    t = np.arange(int(seconds * sr)) / sr
    return amp * np.sin(2 * np.pi * freq * t)


def clicks(bpm: float, seconds: float, sr: int = NATIVE_SR) -> np.ndarray:
    y = np.zeros(int(seconds * sr))
    burst = np.hanning(int(0.01 * sr)) * np.sin(2 * np.pi * 2000 * np.arange(int(0.01 * sr)) / sr)
    for t in np.arange(0.25, seconds - 0.05, 60 / bpm):
        i = int(t * sr)
        y[i:i + len(burst)] += burst
    return 0.8 * y / np.max(np.abs(y))


def midi_hz(n: int) -> float:
    return 440 * 2 ** ((n - 69) / 12)


# --- pure helpers -------------------------------------------------------------

def test_to_dbfs():
    assert ma.to_dbfs(1.0) == 0
    assert ma.to_dbfs(0.5) == pytest.approx(-6.0206, abs=1e-4)
    assert ma.to_dbfs(0.0) == float("-inf")


def test_tempo_grid_matches_values_in_existing_docs():
    # 161.5, 136.0, 129.2, 103.4, 89.1 all appear in Sophia docs.
    assert [round(ma.tempo_grid(n), 1) for n in (16, 19, 20, 25, 29)] == [161.5, 136.0, 129.2, 103.4, 89.1]


@pytest.mark.parametrize("a,b,expected", [
    (103.4, 103.4, "agree"),
    (129.2, 127.0, "agree"),        # within 2%
    (161.5, 80.75, "double/half"),
    (80.75, 161.5, "double/half"),
    (120.0, 80.0, "3:2"),
    (120.0, 100.0, "disagree"),
    (0.0, 120.0, "disagree"),
])
def test_tempo_agreement(a, b, expected):
    assert ma.tempo_agreement(a, b) == expected


def test_grid_cv():
    assert ma.grid_cv(np.array([0.0, 0.5])) is None
    assert ma.grid_cv(np.arange(0, 10, 0.5)) == pytest.approx(0.0, abs=1e-12)
    assert ma.grid_cv(np.array([0.0, 0.5, 1.1, 1.5])) > 0.1


@pytest.mark.parametrize("tonic,mode,expected", [
    (0, "major", "C major"),
    (7, "major", "G major"),
    (3, "major", "E♭ major"),
    (9, "minor", "A minor"),
])
def test_estimate_key_recovers_rotated_profile(tonic, mode, expected):
    profile = ma.MAJOR if mode == "major" else ma.MINOR
    ranked = ma.estimate_key(np.roll(profile, tonic))
    assert ranked[0][0] == expected
    assert ranked[0][1] == pytest.approx(1.0)
    assert len(ranked) == 24


def test_estimate_key_without_pitch_content():
    assert ma.estimate_key(np.zeros(12))[0] == ("n/a", 0.0)
    assert ma.estimate_key(np.full(12, np.nan))[0] == ("n/a", 0.0)


def test_mmss():
    assert ma.mmss(206.4) == "3:26"
    assert ma.mmss(59.6) == "1:00"
    assert ma.mmss(5) == "0:05"


# --- measure() on generated audio ---------------------------------------------

@pytest.fixture(scope="module")
def click_track(tmp_path_factory):
    bpm = ma.tempo_grid(20)  # 129.2, on librosa's grid
    p = write(tmp_path_factory.mktemp("clicks"), "clicks.wav", clicks(bpm, 20))
    return bpm, ma.measure(p)


def test_click_track_tempo_both_methods(click_track):
    bpm, m = click_track
    assert m.tempo_beat == pytest.approx(bpm, abs=0.05)
    assert m.tempo_onset == pytest.approx(bpm, abs=0.05)
    assert m.tempo_agreement == "agree"


def test_click_track_is_quantised_and_percussive(click_track):
    bpm, m = click_track
    assert m.beat_grid_cv is not None and m.beat_grid_cv < 0.03
    assert m.onsets_per_sec == pytest.approx(bpm / 60, rel=0.1)
    assert m.percussive_share > 0.5
    assert not math.isnan(m.key_score)   # no pitch content must not produce NaN scores


def test_sine_peak_duration_and_native_rate(tmp_path):
    m = ma.measure(write(tmp_path, "a440.wav", sine(440, 5, amp=0.5)))
    assert m.peak == pytest.approx(0.5, abs=1e-3)
    assert m.peak_dbfs == pytest.approx(-6.02, abs=0.02)
    assert m.duration == pytest.approx(5.0, abs=0.01)
    assert m.native_sr == NATIVE_SR
    assert m.flatness < 0.05          # tonal
    assert m.percussive_share < 0.2


def harmonic(freq: float, seconds: float, partials: int = 5) -> np.ndarray:
    return sum(sine(freq * k, seconds, amp=0.5 / k) for k in range(1, partials + 1))


@pytest.mark.parametrize("cents", [-40, -20, 0, 10, 20, 40])
def test_tuning_offset_within_documented_3_cents(tmp_path, cents):
    m = ma.measure(write(tmp_path, f"t{cents}.wav", harmonic(440 * 2 ** (cents / 1200), 4)))
    assert m.tuning_cents == pytest.approx(cents, abs=3)


def test_key_of_a_progression(tmp_path):
    # I–IV–V–I in G major, two seconds each.
    chords = [(67, 71, 74), (72, 76, 79), (74, 78, 81), (67, 71, 74)]
    y = np.concatenate([sum(sine(midi_hz(n), 2, amp=0.2) for n in c) for c in chords])
    m = ma.measure(write(tmp_path, "g.wav", y))
    assert m.key == "G major"
    assert m.key_score > m.key_runner_up_score


def test_windows(tmp_path):
    p = write(tmp_path, "w.wav", clicks(ma.tempo_grid(20), 20))
    m = ma.measure(p, window=5)
    assert [(round(w.start), round(w.end)) for w in m.windows] == [(0, 5), (5, 10), (10, 15), (15, 20)]
    assert all(w.onsets_per_sec > 1 for w in m.windows)


def test_short_trailing_window_dropped(tmp_path):
    m = ma.measure(write(tmp_path, "s.wav", sine(440, 11)), window=5)
    assert len(m.windows) == 2       # 0–5, 5–10; the 1-second tail is skipped


# --- output and CLI -----------------------------------------------------------

def test_markdown_block(tmp_path):
    m = ma.measure(write(tmp_path, "My Song v1-1.wav", sine(440, 3)))
    md = ma.to_markdown(m)
    assert md.startswith("`refs/My Song v1-1.wav` — 0:03, tuning **")
    assert "| Tempo | **" in md and "| Key |" in md and "| Beat-grid CV |" in md
    assert "tools/measure_audio.py" in md


def test_main_json_and_missing_file(tmp_path, capsys):
    p = write(tmp_path, "j.wav", sine(440, 3))
    assert ma.main([str(p), "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data[0]["file"] == "j.wav" and math.isclose(data[0]["peak"], 0.5, abs_tol=1e-3)
    assert ma.main([str(tmp_path / "nope.wav")]) == 1
    assert "no such file" in capsys.readouterr().err
