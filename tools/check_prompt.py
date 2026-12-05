#!/usr/bin/env python3
"""Check Suno prompt docs against the hard rules in AGENTS.md / docs/suno-signal-chain.md.

Usage:
    python3 tools/check_prompt.py <doc.md> [<doc.md> ...]

For each doc it extracts the Style, Exclude Styles and Lyrics fields, prints a
counts line ready to paste into the doc, and lists ERROR / WARN findings.
Exit status is 1 if any doc has an ERROR or a field could not be found.

Reads both the current headings (## Style of Music field / ## Exclude Styles
field / ## Lyrics field + PASTE marker) and the older ones (# Style /
## Exclude Style / # Lyrics).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

STYLE_LIMIT = 1000
EXCLUDE_LIMIT = 1000
LYRICS_LIMIT = 5000
EXCLUDE_MAX_ITEMS = 5
PASTE_MARKER = "--- PASTE BELOW THIS LINE ---"

HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*$")
STYLE_H = re.compile(r"^(style of music( field)?|style)$", re.I)
EXCLUDE_H = re.compile(r"^exclude( styles?)?( field)?$", re.I)
LYRICS_H = re.compile(r"^lyrics( field)?$", re.I)
COUNTS_LINE = re.compile(r"(characters|paste everything below)", re.I)

# Upper-case tokens that are ordinary genre/gear vocabulary, not shouting.
CAPS_OK = {"R&B", "EDM", "DJ", "MC", "UK", "US", "LA", "NYC", "FM", "AM", "VHS",
           "CD", "TR", "MPC", "BPM", "SP", "MIDI", "ASMR", "LP", "EP", "A&R", "OST", "II", "III"}


def sections(lines: list[str]) -> list[tuple[str, int, int]]:
    """(heading text, body start, body end) for every markdown heading outside code fences."""
    heads, in_fence = [], False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING.match(line)
        if m:
            heads.append((m.group(1).strip(" *"), i))
    out = []
    for n, (text, i) in enumerate(heads):
        end = heads[n + 1][1] if n + 1 < len(heads) else len(lines)
        out.append((text, i + 1, end))
    return out


def body(lines: list[str], start: int, end: int) -> str:
    return "\n".join(lines[start:end]).strip()


def strip_trailing_rule(text: str) -> str:
    return re.sub(r"\n-{3,}\s*$", "", text).strip()


def extract(text: str) -> dict[str, str | None]:
    lines = text.splitlines()
    secs = sections(lines)
    found: dict[str, str | None] = {"style": None, "exclude": None, "lyrics": None}
    for head, s, e in secs:
        if found["style"] is None and STYLE_H.match(head):
            found["style"] = strip_trailing_rule(body(lines, s, e))
        elif found["exclude"] is None and EXCLUDE_H.match(head):
            found["exclude"] = strip_trailing_rule(body(lines, s, e))

    if PASTE_MARKER in lines:
        start = lines.index(PASTE_MARKER) + 1
        end = next((e for _, s, e in secs if s <= start <= e), len(lines))
        found["lyrics"] = body(lines, start, end)
    else:
        for head, s, e in secs:
            if LYRICS_H.match(head):
                chunk = [l for l in lines[s:e] if not COUNTS_LINE.search(l)]
                found["lyrics"] = "\n".join(chunk).strip()
                break
    return found


def check(path: Path) -> tuple[str, list[str], list[str]]:
    text = path.read_text(encoding="utf-8")
    f = extract(text)
    errors, warns = [], []

    for name in ("style", "exclude", "lyrics"):
        if f[name] is None:
            errors.append(f"{name} field not found (check the heading against docs/prompt-doc-template.md)")
    style, exclude, lyrics = f["style"] or "", f["exclude"] or "", f["lyrics"] or ""

    # --- limits
    if len(style) > STYLE_LIMIT:
        errors.append(f"style field {len(style)} chars > {STYLE_LIMIT}")
    if len(exclude) > EXCLUDE_LIMIT:
        errors.append(f"exclude field {len(exclude)} chars > {EXCLUDE_LIMIT}")
    if len(lyrics) > LYRICS_LIMIT:
        errors.append(f"lyrics field {len(lyrics)} chars > {LYRICS_LIMIT}")

    # --- style field
    if style:
        if re.search(r"\bbpm\b", style, re.I):
            errors.append("style: mentions BPM (describe tempo; measured BPM goes in the measurement block)")
        if re.search(r"\d+\s*(-|–|to)\s*\d+", style):
            errors.append("style: numeric range")
        if re.search(r"max[\s_]*mode|quality\s*:|\[[^\]]*:[^\]]*\]", style, re.I):
            errors.append("style: MAX MODE / bracketed pseudo-parameter tags")
        if re.search(r"[\"“”]", style):
            errors.append("style: quotation marks (can be sung)")
        caps = sorted({w for w in re.findall(r"\b[A-Z][A-Z&']{1,}\b", style) if w not in CAPS_OK})
        if caps:
            warns.append(f"style: ALL-CAPS words {caps} (caps belong in the lyrics box)")
        if re.search(r"\byou(r|rs)?\b", style, re.I):
            warns.append("style: second person (you/your) reads as a lyric")
        if re.search(r"\b\w+-style\b|in the style of", style, re.I):
            warns.append("style: '-style' / 'in the style of' — check it isn't an artist name")
        loose = re.sub(r"\b\d+/\d+\b|\b(19|20)?\d0s\b|\b(808|909|303|707)s?\b|\bbpm\b", "", style, flags=re.I)
        if re.search(r"\d", loose):
            warns.append("style: digits other than meters (4/4), decades (1970s) or drum machines (808) — may be sung")

    # --- exclude
    if exclude:
        items = [i for i in re.split(r"[,\n]", exclude) if i.strip()]
        if len(items) > EXCLUDE_MAX_ITEMS:
            errors.append(f"exclude: {len(items)} items > {EXCLUDE_MAX_ITEMS}")

    # --- lyrics
    if lyrics:
        if not re.search(r"\[end\]\s*$", lyrics, re.I):
            errors.append("lyrics: does not end with [End]")
        sung = re.sub(r"\[[^\]]*\]", "", lyrics)
        nums = sorted(set(re.findall(r"\d+", sung)))
        if nums:
            warns.append(f"lyrics: numerals outside tags {nums[:8]} — spell them as sung")
        if re.search(r"max[\s_]*mode|\[quality\s*:", lyrics, re.I):
            errors.append("lyrics: MAX MODE / pseudo-parameter tags")

    # --- doc hygiene
    if re.search(r"/Users/[^\s`']+", text):
        warns.append("doc: absolute /Users/... path — cite reference audio as refs/<filename>")

    counts = (f"Style field: {len(style):,} characters (limit 1,000) · "
              f"Exclude: {len(exclude):,} · "
              f"Lyrics field: {len(lyrics):,} characters (limit 5,000).")
    return counts, errors, warns


def main(argv: list[str]) -> int:
    if not argv:
        print((__doc__ or "").strip())
        return 2
    failed = False
    for arg in argv:
        path = Path(arg)
        counts, errors, warns = check(path)
        status = "FAIL" if errors else "ok"
        failed |= bool(errors)
        print(f"{status}  {path}")
        print(f"    {counts}")
        for e in errors:
            print(f"    ERROR {e}")
        for w in warns:
            print(f"    WARN  {w}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
