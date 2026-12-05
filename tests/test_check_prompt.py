"""Tests for tools/check_prompt.py.

Run: uv run pytest
"""
from __future__ import annotations

from pathlib import Path

import pytest

import check_prompt as cp

REPO = Path(__file__).resolve().parents[1]

STYLE = ("Defiant and brooding, slow-burning mid-tempo soul-sampling hip-hop with a "
         "half-time backbeat, warm analog compression, wide stereo image")
EXCLUDE = "synthesizers, autotune, male vocals"
LYRICS = "[Verse 1: dry close vocal]\nHello there\n\n[Chorus]\nSing it out\n[End]"


def doc(style: str = STYLE, exclude: str = EXCLUDE, lyrics: str = LYRICS,
        extra_after: str = "", header: str = "") -> str:
    """A prompt doc in the current template layout."""
    return f"""# Song — v2 (test)

{header}
## Style of Music field
{style}

## Exclude Styles field
{exclude}

## Sliders
**Model: v6, not v6-wild.** Variety **0**

---

## Lyrics field
Paste everything below the line.
Style field: 0 characters (limit 1,000) · Exclude: 0 · Lyrics field: 0 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
{lyrics}
{extra_after}"""


def run(tmp_path: Path, text: str):
    p = tmp_path / "doc.md"
    p.write_text(text, encoding="utf-8")
    return cp.check(p)


def has(items: list[str], fragment: str) -> bool:
    return any(fragment in i for i in items)


# --- extraction ---------------------------------------------------------------

def test_extracts_template_layout_exactly():
    f = cp.extract(doc())
    assert f["style"] == STYLE
    assert f["exclude"] == EXCLUDE
    assert f["lyrics"] == LYRICS


def test_lyrics_stop_at_next_heading_after_paste_marker():
    f = cp.extract(doc(extra_after="\n## If a render misses\n| a | b |\n"))
    assert f["lyrics"] == LYRICS


def test_extracts_legacy_headings():
    text = f"""# Song — v3A

# Style

{STYLE}

## Exclude Style

{EXCLUDE}

## Settings
stuff

# Lyrics

{LYRICS}

## If a render misses
| x | y |
"""
    f = cp.extract(text)
    assert f == {"style": STYLE, "exclude": EXCLUDE, "lyrics": LYRICS}


def test_legacy_lyrics_skip_counts_line():
    text = f"## Style\n{STYLE}\n\n## Exclude Styles\n{EXCLUDE}\n\n## Lyrics field\n" \
           f"Lyrics field: 99 characters (limit 5,000).\n\n{LYRICS}\n"
    assert cp.extract(text)["lyrics"] == LYRICS


def test_headings_inside_code_fences_are_ignored():
    text = doc(header="```markdown\n## Style of Music field\nfake fenced style\n```\n")
    assert cp.extract(text)["style"] == STYLE


def test_trailing_horizontal_rule_not_counted():
    text = f"## Style of Music field\n{STYLE}\n\n---\n\n## Exclude Styles field\n{EXCLUDE}\n"
    assert cp.extract(text)["style"] == STYLE


# --- counts -------------------------------------------------------------------

def test_counts_line_format(tmp_path):
    counts, errors, warns = run(tmp_path, doc())
    assert counts == (f"Style field: {len(STYLE):,} characters (limit 1,000) · "
                      f"Exclude: {len(EXCLUDE):,} · "
                      f"Lyrics field: {len(LYRICS):,} characters (limit 5,000).")
    assert errors == [] and warns == []


@pytest.mark.parametrize("field,limit", [("style", 1000), ("exclude", 1000), ("lyrics", 5000)])
def test_limits_are_inclusive(tmp_path, field, limit):
    if field == "lyrics":
        at = "a" * (limit - len("\n[End]")) + "\n[End]"
        over = "a" + at
    elif field == "exclude":
        at, over = "a" * limit, "a" * (limit + 1)
    else:
        at, over = "slow " * (limit // 5), "slow " * (limit // 5) + "x"
        at = at[:limit]
    _, errors, _ = run(tmp_path, doc(**{field: at}))
    assert not has(errors, "chars >"), errors
    _, errors, _ = run(tmp_path, doc(**{field: over}))
    assert has(errors, f"{field} field")


def test_missing_field_is_an_error(tmp_path):
    text = doc().replace("## Exclude Styles field", "## Something else")
    _, errors, _ = run(tmp_path, text)
    assert has(errors, "exclude field not found")


# --- style rules --------------------------------------------------------------

@pytest.mark.parametrize("style,fragment", [
    ("club trap at 103 BPM, crisp hats", "mentions BPM"),
    ("house groove around 120 to 124, crisp hats", "numeric range"),
    ("house groove 120-124, crisp hats", "numeric range"),
    ("MAX MODE, warm soul", "pseudo-parameter"),
    ("[QUALITY: MAX] warm soul", "pseudo-parameter"),
    ('warm soul with a "rise up" refrain', "quotation marks"),
])
def test_style_errors(tmp_path, style, fragment):
    _, errors, _ = run(tmp_path, doc(style=style))
    assert has(errors, fragment), errors


@pytest.mark.parametrize("style,fragment", [
    ("LOUD warm soul", "ALL-CAPS"),
    ("warm soul that makes you dance", "second person"),
    ("Rapsody-style conscious rap", "-style"),
    ("warm soul in the style of a legend", "-style"),
    ("warm soul with 3 horns", "digits other than"),
])
def test_style_warnings(tmp_path, style, fragment):
    _, _, warns = run(tmp_path, doc(style=style))
    assert has(warns, fragment), warns


@pytest.mark.parametrize("style", [
    "tender 4/4 ballad breaking into a swinging 6/8",
    "1970s piano rock and 80s synth sheen",
    "booming 808 sub-bass and 909 claps",
    "glossy R&B polish, festival EDM energy",
])
def test_style_allowed_vocabulary(tmp_path, style):
    _, errors, warns = run(tmp_path, doc(style=style))
    assert errors == [] and warns == [], (errors, warns)


# --- exclude rules ------------------------------------------------------------

def test_exclude_five_items_ok_six_is_error(tmp_path):
    five = "a, b, c, d, e"
    _, errors, _ = run(tmp_path, doc(exclude=five))
    assert errors == []
    _, errors, _ = run(tmp_path, doc(exclude=five + ", f"))
    assert has(errors, "6 items > 5")


# --- lyrics rules -------------------------------------------------------------

def test_lyrics_must_end_with_end_tag(tmp_path):
    _, errors, _ = run(tmp_path, doc(lyrics="[Verse]\nHello"))
    assert has(errors, "does not end with [End]")


def test_end_tag_case_insensitive(tmp_path):
    _, errors, _ = run(tmp_path, doc(lyrics="[Verse]\nHello\n[end]"))
    assert errors == []


def test_numerals_in_tags_ok_in_sung_lines_warn(tmp_path):
    _, _, warns = run(tmp_path, doc(lyrics="[Verse 1]\nHello\n[End]"))
    assert not has(warns, "numerals")
    _, _, warns = run(tmp_path, doc(lyrics="[Verse 1]\nCount to 10\n[End]"))
    assert has(warns, "numerals outside tags ['10']")


def test_max_mode_in_lyrics_is_error(tmp_path):
    _, errors, _ = run(tmp_path, doc(lyrics="[QUALITY: MAX]\nHello\n[End]"))
    assert has(errors, "lyrics: MAX MODE")


# --- doc hygiene --------------------------------------------------------------

def test_absolute_user_path_warns(tmp_path):
    text = doc(header="`/Users/someone/Downloads/song.wav`\n")
    _, _, warns = run(tmp_path, text)
    assert has(warns, "absolute /Users/")


def test_refs_relative_path_ok(tmp_path):
    _, _, warns = run(tmp_path, doc(header="`refs/song 1-1.wav`\n"))
    assert warns == []


# --- CLI ----------------------------------------------------------------------

def test_main_exit_codes(tmp_path, capsys):
    good = tmp_path / "good.md"
    good.write_text(doc(), encoding="utf-8")
    bad = tmp_path / "bad.md"
    bad.write_text(doc(style="trap at 140 BPM"), encoding="utf-8")
    assert cp.main([str(good)]) == 0
    assert cp.main([str(good), str(bad)]) == 1
    assert cp.main([]) == 2
    out = capsys.readouterr().out
    assert "ok  " in out and "FAIL  " in out and "ERROR style: mentions BPM" in out


# --- regression against a real doc --------------------------------------------

def test_embers_v6_counts_match_its_recorded_counts():
    """Embers-Homecoming-6 records 771 / 85 / 4,712, counted when it was written."""
    path = REPO / "catalog/sophia/ost/lyrics/Embers-Homecoming-6.md"
    counts, errors, _ = cp.check(path)
    assert "Style field: 771 characters" in counts
    assert "Exclude: 85" in counts
    assert "Lyrics field: 4,712 characters" in counts
    assert errors == []
