---
description: Apply the Suno signal chain to a seed doc and write its next prompt doc
argument-hint: <seed-file> <direction; optional "keep:" and "avoid:" notes>
---

Apply the Suno signal chain to a seed and write the next prompt doc.

Arguments: $ARGUMENTS

- The first argument is the seed file. A bare filename means `catalog/*/*/lyrics/<file>`; find it and confirm the match.
- Everything after it is the **direction**: what this version should change or achieve. Text after `keep:` says what must stay (default: the lyrics, untouched). Text after `avoid:` lists anything to stay away from.
- If the seed is missing or the direction is empty, ask me before doing anything.

Follow AGENTS.md. In particular:

1. Read `docs/suno-signal-chain.md` and `docs/prompt-doc-template.md` first.
2. Take the reference render from the seed's Audio Influence Reference section and confirm it exists in `refs/`. If it's missing, stop and ask me.
3. Find the song's existing versions (filenames and headings) and name the new doc `<Song-Title>-v<N>.md`, N = next after the highest. Never edit the seed or older versions.
4. Measure the reference with `uv run tools/measure_audio.py` and put the block under "Measured from the reference render".
5. Rebuild the style field from the seed's intent: no artist or song names, no BPM, no MAX/quality tags, comma fragments, front-weighted. Exclude ≤ 5 items.
6. Keep the seed's lyrics unless `keep:` allows edits; add parameterised section tags, repeat the chorus verbatim, end with `[End]`.
7. Add "What changed from <seed>" with a reason for each change.
8. Run `uv run tools/check_prompt.py` on the new doc, paste its counts line, fix every ERROR.
9. Report: the new file, the check result, and anything you were unsure of, with confidence tiers.

Don't commit.
