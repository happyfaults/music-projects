# Prompt doc template

Every agent-generated Suno prompt doc follows this layout. Copy from `# Song Title` down.
Sections in square brackets are optional. Keep headings exactly as written: `tools/check_prompt.py` finds the fields by them.

The rules each field must meet are in `docs/suno-signal-chain.md`; the checklist is in `AGENTS.md`.

---

```markdown
# Song Title — vN (what this version changes, in a few words)

Built from `Song-Title-v(N-1).md` (left unchanged). One short paragraph: the direction, and what it fuses or fixes.
Never name a real artist or song here or anywhere in a field. Describe the sound.

## Audio Influence Reference
**Recommended: <reference or "no audio reference">.** Why.

`refs/<exact filename>.wav` at Audio Influence **NN**, clipped <M:SS–M:SS> (<why that clip>).

## Measured from the reference render
For checking renders, not for the style field.

| | Measured | Note |
|---|---|---|
| Tempo | **NNN BPM** | method / agreement |
| Key | ... | |
| Length | M:SS | |

## Style of Music field
<one paragraph of comma-joined descriptive fragments, ≤ 1,000 characters>

## Exclude Styles field
<at most five items, comma-separated>

## Sliders
**Model: v6, not v6-wild.** Style Influence **NN** · Weirdness **NN** · Variety **0** [· Audio Influence **NN**]

[Max Mode toggle (the app switch, never typed): only for long tracks or drift.]

[## Arrangement]
[| Section | Feel | Change from v(N-1) | table]

## What changed from v(N-1)
- One bullet per change, with the reason. When testing, change one thing.

[## If a render misses]
[| Symptom | Fix | table. Fix the word order first, then inpaint/section-edit, re-roll last]

---

## Lyrics field
Paste everything below the line.
Style field: NNN characters (limit 1,000) · Exclude: NN · Lyrics field: N,NNN characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Performer note: instruments, lead voice, backing voices]

[Intro: sparse, atmospheric, no drums]
...

[Verse 1: dry close vocal, minimal arrangement]
...

[Chorus: full production, layered stacks]
<chorus text, repeated verbatim under every [Chorus] tag>

[Outro: reverb tail]
[End]
```

---

## Notes on the layout

- **The counts line** comes from `python3 tools/check_prompt.py <file>`. It is never an estimate.
- **Nothing after the lyrics.** Everything below `--- PASTE BELOW THIS LINE ---` gets pasted into Suno, so analysis sections go above `## Lyrics field`.
- **Variant sets** (several docs differing on purpose, e.g. `Song-v3A` … `Song-v3D`) get a `Song-v3-index.md` with a table of what each doc varies. Docs that differ in only one column can be compared directly.
- **Older docs** use other headings (`# Style`, `## Exclude Style`, `# Lyrics`, "Audience Influence Reference"). The check script still reads them. New docs use the headings above.
