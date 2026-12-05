# Music projects — agent protocol

This repo holds song lyrics and Suno prompts. Agents turn the user's lyrics and seed prompts into Suno-ready **prompt docs**, one version at a time.

## Sources, in order of precedence

1. **The user's instructions in the conversation.**
2. **`docs/suno-signal-chain.md`**: how Suno v6 prompts are written, with an evidence ledger. Read it before writing or revising any prompt doc.
3. **`docs/prompt-doc-template.md`**: the file layout every prompt doc uses.
4. **Recent prompt docs** (e.g. `catalog/sophia/ost/lyrics/Embers-Homecoming-6.md`, `Truth-or-Dare-3A.md`) as worked examples of tone and depth.

Seeds and older docs are **inputs, not models**. Many contain patterns the signal chain retired (`[QUALITY: MAX]` tags, artist names, pinned BPM). Never copy those forward.

The signal chain was last revised **4 Dec 2026** and says to re-check when Suno publishes a v6 prompting guide. If you learn of newer official Suno guidance, tell the user before relying on it. Don't edit the guide unless asked.

**Third-party sources are graded** A–D with `docs/source-grading.md` (Suno's own pages are Official and outrank them). Every time the signal chain is re-researched, re-grade **all** third-party citations, not just new ones, and update the guide's *Third-party sources, graded* table with the date checked. Don't cite a third-party source in the guide without a grade.

## Layout

```
AGENTS.md, CLAUDE.md          this protocol (CLAUDE.md imports this file)
docs/                         signal-chain guide, prompt-doc template, source-grading rubric
docs/plans/ISSUE-<N>/         spec, execution plan, evidence per issue (template: docs/plans/_template/)
tools/check_prompt.py         field counts + rule check for prompt docs
tools/measure_audio.py        tempo, key, tuning etc. of a reference render (librosa)
tools/precommit.py            pre-commit checks; .githooks/pre-commit calls it
pyproject.toml, uv.lock       Python env for tools/ (uv, Python 3.12 via .python-version)
tests/                        pytest tests, one test_<tool>.py per script in tools/
tmp/                          all scratch work (gitignored)
catalog/                      all music projects, one folder each
catalog/<project>/README.md   project facts: voices, references, album notes
catalog/<project>/<album>/lyrics/  seeds and prompt docs
catalog/<project>/<album>/refs     symlink to reference audio (gitignored)
```

Current project: `catalog/sophia/` (see `catalog/sophia/README.md`). New projects go in `catalog/<project>/` with the same shape.

## File naming

- **Seeds** are the user's raw inputs: `Song-Title-seed.md`. Older seeds use `-1`, `-orig`, `-original` or have no suffix.
- **A seed names its reference render** as `refs/<exact filename>.wav`, under an `## Audio Influence Reference` heading (older seeds say "Audience Influence Reference"). Use that render. If a seed has none, or the file isn't in `refs/`, stop and ask the user; don't pick one yourself.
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
- **No real artist, band, producer or song names** in any field Suno sees (style, exclude, lyrics, including bracket tags). Suno v6 reportedly bans them (unconfirmed by Suno; see the signal chain), and describing the sound is the better prompt anyway. Also no "<Name>-style" constructions (✓ warns on `-style` / "in the style of").
- **Style field ≤ 1,000 characters** (✓). Write descriptive fragments joined by commas, front-weighted: the most important descriptor first.
  - No BPM numbers or numeric ranges (✓). Describe tempo with feel, genre and subdivision words; measured BPM goes in the measurement block.
  - No ALL-CAPS words (✓ warns), no quotation marks (✓), no second person or imperatives such as "make it soar" (✓ warns on "you/your").
  - No `MAX MODE`, `[QUALITY: …]` or other bracketed pseudo-parameters (✓).
  - Use perceptual production words (warm analog compression, close-mic'd and dry), not process words (sidechain compression, wide dynamic range).
- **Exclude Styles: at most five items** (✓). Use it for negatives; negatives inside the style field are unreliable.
- **Lyrics field ≤ 5,000 characters** (✓). Use parameterised section tags such as `[Verse 1: dry close vocal]`. Repeat chorus text verbatim under every chorus tag. End with `[End]` (✓). No numerals in sung lines; spell numbers as they are sung (✓ warns).
- **Sliders** default to Style Influence 70–85, Weirdness 35–50. Audio Influence about 55 with a reference, lower if the reference's vocal is flawed (signal chain, Stage 03b).

## Reference audio

- Reference renders live outside the repo in `~/happyfaults/music-assets/<project>/` and are symlinked in as `catalog/<project>/<album>/refs`. They are **gitignored** and are not in git, worktrees or clones.
- In docs, cite audio as **`refs/<exact filename>.wav`**, relative to the album folder. Never use absolute `/Users/...` paths (✓ warns).
- `refs/` holds thousands of files. Look files up by name (`ls refs/ | grep -i "song title"`). Don't list, glob, `find` or `du` the whole folder. Claude Code's Glob does not skip gitignored paths.
- Never modify, move or delete anything under `refs/`.

## Git safety

- **Never run `git clean` with `-x` or `-X`**, and never `rm -rf` on `refs` or `music-assets`. The reference audio is irreplaceable and git can't restore it.
- Commit only when the user asks. Don't commit audio, logs or anything gitignored.
- **The pre-commit hook** (`.githooks/pre-commit` → `tools/precommit.py`) blocks a commit that stages audio or `refs/`, a prompt doc (`lyrics/<Song>-vN.md`) failing `check_prompt.py`, or code changes with failing tests. Enable it once per clone: `git config core.hooksPath .githooks`.
- **Never bypass the hook** (`--no-verify`). If it blocks, fix the cause. Only the user may decide to skip it.

## Python tools

- Run every script in `tools/` with **`uv run tools/<script>.py`**. uv uses the project's `.venv` (Python 3.12, pinned in `.python-version`), creating or syncing it if needed. Don't call `python3` directly: on this machine that is miniconda 3.10.
- Add dependencies with `uv add <package>`. It updates `pyproject.toml` and `uv.lock`; commit both. Never `pip install` into `.venv`.
- **Every script in `tools/` ships with tests** in `tests/test_<script>.py`, in the same change. Write them test-first (see *Test-driven development* below).
  - Run `uv run pytest` before handing over or committing, and report the result. Don't commit with failing tests.
  - Tests use small inline fixtures written to `tmp_path`. Never read or write `refs/` audio in tests. For audio tools, generate short signals (e.g. a click track at a known tempo, a sine at a known pitch) with numpy.
  - Assert exact values where the tool is deterministic. A regression test against a real doc in the repo is fine when that doc is a finished version (finished versions are never edited).
  - A test added to code that already exists hasn't been seen red. Break the code once on purpose, confirm the test fails, then restore it.
- Python stays on 3.12 because audio libraries (librosa → numba) support new Python releases late.
- In a sandboxed session, uv needs write access to its cache (`~/.cache/uv`). If uv fails with "Operation not permitted", that is the sandbox, not the project.

## Test-driven development

Tools change by red → green → refactor:

1. **Red.** Write the test for the new behaviour first: a new check, option or output field. For a bug, write a test that reproduces it. Run `uv run pytest` and **see it fail for the right reason** (an assertion, not an import error or typo).
2. **Green.** Write the least code that makes it pass. Run the whole suite.
3. **Refactor.** Clean up only while everything is green, and rerun after each change.

- Decide what counts as correct before writing code: the exact value, or the tolerance and why. Example: tuning is ±3 cents because that is the estimator's measured precision, not a guess.
- One behaviour per cycle. Don't batch several features under one red.
- Report each cycle briefly: the failing test, then the passing run.
- Exempt: doc-only changes and lyrics/prompt docs (those are checked by `check_prompt.py`, not by TDD).

## Plans and issues

New tools, new rules that change what passes or fails, and changes touching `refs/` or git hooks start with a plan. One-line fixes and doc edits don't.

- **Create the issue first.** It gives the work its number. Then copy `docs/plans/_template/` to `docs/plans/ISSUE-<N>/`, where N is the GitHub issue number with no padding.
- **One folder per issue**:
  - `README.md` links the issue and indexes the files.
  - `spec.md` covers what and why: problem, interface, acceptance tests (AT1, AT2, …), out of scope, open questions.
  - `execution-plan.md` covers how: ordered red → green steps, each tied to an acceptance test.
  - `evidence.md` is the proof: the red and green runs, mutation checks, real-data checks and the final suite, each labelled with its confidence tier.
  - Add other files only when they earn their place, e.g. `research.md`, or measurements too big for `evidence.md`.
- **The tracking** lives in the GitHub issue on `happyfaults/music-projects`: status, discussion, decisions. The issue body links `docs/plans/ISSUE-<N>/` and lists the acceptance tests as a checklist.
- **The user approves the plan** (in chat or on the issue) **before code is written.** The acceptance tests become the first red tests, one for one.
- Commits reference the issue (`Refs #N`). The last one closes it (`Closes #N`).
- When the spec changes during the work, edit `spec.md` (under *Changes to this spec*) and note the change on the issue. Don't keep a status field in the folder; the issue is the status.
- Fill `evidence.md` as you go, not afterwards. A step isn't done until its evidence is recorded.
- **Run every `gh` command through direnv**: `direnv exec . gh …`. `.envrc` sets `GH_TOKEN` for the happyfaults account from the macOS keychain (item `gh-token-happyfaults`). A plain `gh` in a non-interactive shell skips direnv and falls back to the machine's default login, which is the business account.
- **Check the GitHub account first.** Before any `gh` command that writes (create an issue, comment, close), run `direnv exec . gh api user --jq .login`. It must print `happyfaults`. If it prints anything else, or direnv reports the keychain item missing, stop and tell the user. Never post from another account.
- Never print, echo or log `GH_TOKEN`, and never write a token into any file.

## Temporary files

- **All scratch work goes in the repo's `tmp/`** (gitignored): intermediate files, generated drafts, test runs, downloads to inspect. Use a subfolder per task, e.g. `tmp/<task>/`.
- **Never** use the system temp folders (`/tmp`, `$TMPDIR`, `/var/folders/…`), a session scratchpad, or loose temp files anywhere else in the repo.
- Code follows the same rule: tools write scratch files under `<repo>/tmp/` and remove them when done (see `tools/precommit.py`). pytest's `tmp_path` is set to `tmp/pytest` in `pyproject.toml`, so run pytest from the repo root.
- Files meant for the user to copy elsewhere (e.g. a settings file) are generated into `tmp/`, followed by the exact `cp` command.
- `tmp/` is disposable. Never keep anything there that matters; deliverables go in their proper folder.

## Measurements

Reference measurements belong in the doc's `## Measured from the reference render` block. They are for checking renders, never for the style field.

```
uv run tools/measure_audio.py "catalog/sophia/ost/refs/<file>.wav"              # markdown block, ready to paste
uv run tools/measure_audio.py "catalog/sophia/ost/refs/<file>.wav" --window 15  # plus a per-15-second table
uv run tools/measure_audio.py "catalog/sophia/ost/refs/<file>.wav" --json
```

Run it from the repo root. The block it prints cites the file as `refs/<file>.wav`, the form docs use.

- It uses librosa's defaults (22,050 Hz, hop 512), the same as the older Sophia measurements, so new and old figures compare directly. Tempos fall on librosa's grid (… 136.0, 129.2, 123.0 …).
- **Tempo:** two methods (beat tracker and onset autocorrelation). When they don't agree, report both. "double/half" is the usual octave ambiguity: decide by ear and genre.
- **Tuning** is good to about ±3 cents, and an in-tune tone reads +1. Treat |tuning| ≤ 3 as in tune.
- **Key** comes from Krumhansl-Kessler profiles on the harmonic layer. When the runner-up's score is close, say so and verify by ear. Never put a measured key in the style field.
- **Percussive share** here is energy after HPSS. Older docs used a different definition (e.g. Neti Neti v5-4: 30.4% old, 41% here), so don't compare across the two.
- Anything outside the tool (sub-bass band shares, section timings) is still allowed. Say which tool and method produced it.

## Confidence on claims

Label claims with their tier, especially about Suno behaviour:
- **Validated**: you ran something and saw the output (the check script, an audio measurement).
- **Sourced**: from the signal chain, Suno's docs, or a file in this repo. Cite it.
- **Pattern-matched**: prior knowledge only. Flag it.

Character counts, limits and rule compliance are always checkable. Run the script rather than estimating.
