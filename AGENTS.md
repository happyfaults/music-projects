# Music projects — agent protocol

This repo holds song lyrics and Suno prompts. Agents turn the user's lyrics and seed prompts into Suno-ready **prompt docs**, one version at a time.

## Sources, in order of precedence

1. **The user's instructions in the conversation.**
2. **`docs/suno-signal-chain.md`**: how Suno v6 prompts are written, with an evidence ledger. Read it before writing or revising any prompt doc.
3. **`docs/prompt-doc-template.md`**: the file layout every prompt doc uses.
4. **Recent prompt docs** (e.g. `sophia/ost/lyrics/Embers-Homecoming-6.md`, `Truth-or-Dare-3A.md`) as worked examples of tone and depth.

Seeds and older docs are **inputs, not models**. Many contain patterns the signal chain retired (`[QUALITY: MAX]` tags, artist names, pinned BPM). Never copy those forward.

The signal chain was last revised **12 Sep 2026** and says to re-check when Suno publishes a v6 prompting guide. If you learn of newer official Suno guidance, tell the user before relying on it. Don't edit the guide unless asked.

## Layout

```
AGENTS.md, CLAUDE.md          this protocol (CLAUDE.md imports this file)
docs/                         signal-chain guide, prompt-doc template
tools/check_prompt.py         field counts + rule check for prompt docs
pyproject.toml, uv.lock       Python env for tools/ (uv, Python 3.12 via .python-version)
tests/                        pytest tests, one test_<tool>.py per script in tools/
<project>/README.md           project facts: voices, references, album notes
<project>/<album>/lyrics/     seeds and prompt docs
<project>/<album>/refs        symlink to reference audio (gitignored)
```

Current project: `sophia/` (see `sophia/README.md`).

## File naming

- **Seeds** are the user's raw inputs: `Song-Title-seed.md`. Older seeds use `-1`, `-orig`, `-original` or have no suffix.
- **Prompt docs** are agent output: `Song-Title-vN.md`. The `# Title — vN` heading must match the filename's N.
- **Variant sets** use letters (`Song-Title-v3A.md` … `-v3D.md`) plus a `Song-Title-v3-index.md` table of what each varies.
- To find the next N, look at both the filenames and the headings of the existing docs for that song. Older docs don't always agree with each other.

## Workflow

1. **Never edit an earlier version in place.** Write `vN+1` and leave `vN` untouched. Exception: the user asks for a fix to a specific file.
2. **State the lineage.** Open with "Built from `<file>`", and keep a `## What changed from vN` section with the reason for each change.
3. **Change one variable per version when testing** (the signal chain's own rule). If the user asks for several changes at once, do them, and say they can't be told apart in the render.
4. **Run the check before handing over:**
   ```
   uv run tools/check_prompt.py <doc.md>
   ```
   Paste its counts line into the doc. Fix every ERROR. Mention any WARN you leave in place and why.
5. **Report what you changed** and the check result, with confidence tiers (see below).

## Hard rules for the three Suno fields

From `docs/suno-signal-chain.md`. The check script catches the ones marked ✓.

- **Model v6, not v6-wild. Variety 0.** State both in Sliders.
- **No real artist, band, producer or song names** in any field Suno sees (style, exclude, lyrics, including bracket tags). Suno v6 bans them. Describe the sound. Also no "<Name>-style" constructions (✓ warns on `-style` / "in the style of").
- **Style field ≤ 1,000 characters** (✓). Write descriptive fragments joined by commas, front-weighted: the most important descriptor first.
  - No BPM numbers or numeric ranges (✓). Describe tempo with feel, genre and subdivision words; measured BPM goes in the measurement block.
  - No ALL-CAPS words (✓ warns), no quotation marks (✓), no second person or imperatives such as "make it soar" (✓ warns on "you/your").
  - No `MAX MODE`, `[QUALITY: …]` or other bracketed pseudo-parameters (✓).
  - Use perceptual production words (warm analog compression, close-mic'd and dry), not process words (sidechain compression, wide dynamic range).
- **Exclude Styles: at most five items** (✓). Use it for negatives; negatives inside the style field are unreliable.
- **Lyrics field ≤ 5,000 characters** (✓). Use parameterised section tags such as `[Verse 1: dry close vocal]`. Repeat chorus text verbatim under every chorus tag. End with `[End]` (✓). No numerals in sung lines; spell numbers as they are sung (✓ warns).
- **Sliders** default to Style Influence 70–85, Weirdness 35–50. Audio Influence about 55 with a reference, lower if the reference's vocal is flawed (signal chain, Stage 03b).

## Reference audio

- Reference renders live outside the repo in `~/happyfaults/music-assets/<project>/` and are symlinked in as `<project>/<album>/refs`. They are **gitignored** and are not in git, worktrees or clones.
- In docs, cite audio as **`refs/<exact filename>.wav`**, relative to the album folder. Never use absolute `/Users/...` paths (✓ warns).
- `refs/` holds thousands of files. Look files up by name (`ls refs/ | grep -i "song title"`). Don't list, glob, `find` or `du` the whole folder. Claude Code's Glob does not skip gitignored paths.
- Never modify, move or delete anything under `refs/`.

## Git safety

- **Never run `git clean` with `-x` or `-X`**, and never `rm -rf` on `refs` or `music-assets`. The reference audio is irreplaceable and git can't restore it.
- Commit only when the user asks. Don't commit audio, logs or anything gitignored.

## Python tools

- Run every script in `tools/` with **`uv run tools/<script>.py`**. uv uses the project's `.venv` (Python 3.12, pinned in `.python-version`), creating or syncing it if needed. Don't call `python3` directly: on this machine that is miniconda 3.10.
- Add dependencies with `uv add <package>`. It updates `pyproject.toml` and `uv.lock`; commit both. Never `pip install` into `.venv`.
- **Every script in `tools/` ships with tests** in `tests/test_<script>.py`, in the same change. A new rule, check or option gets a test that fails without it. A bug fix gets a regression test.
  - Run `uv run pytest` before handing over or committing, and report the result. Don't commit with failing tests.
  - Tests use small inline fixtures written to `tmp_path`. Never read or write `refs/` audio in tests. For audio tools, generate short signals (e.g. a click track at a known tempo, a sine at a known pitch) with numpy.
  - Assert exact values where the tool is deterministic. A regression test against a real doc in the repo is fine when that doc is a finished version (finished versions are never edited).
  - After writing a test, break the code once on purpose and confirm the test fails, so it isn't passing vacuously.
- Python stays on 3.12 because audio libraries (librosa → numba) support new Python releases late.
- In a sandboxed session, uv needs write access to its cache (`~/.cache/uv`). If uv fails with "Operation not permitted", that is the sandbox, not the project.

## Measurements

Reference measurements (tempo, key, tuning, beat-grid CV, length) belong in the doc's `## Measured from the reference render` block, labelled with the source file and method. They are for checking renders, never for the style field. The repo has no measurement script yet. Say which tool and method you used for each figure, and say when two methods disagree.

## Confidence on claims

Label claims with their tier, especially about Suno behaviour:
- **Validated**: you ran something and saw the output (the check script, an audio measurement).
- **Sourced**: from the signal chain, Suno's docs, or a file in this repo. Cite it.
- **Pattern-matched**: prior knowledge only. Flag it.

Character counts, limits and rule compliance are always checkable. Run the script rather than estimating.
