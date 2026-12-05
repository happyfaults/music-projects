# Sophia

Original soundtrack (`ost/`) for the Sophia project.

## Folders

- `ost/lyrics/`: seeds and prompt docs, one file per song version.
- `ost/refs`: symlink to `~/happyfaults/music-assets/sophia-ost`, the Suno renders used as Audio Influence references (about 7,700 WAVs plus `.m3u` playlists, ~360 GB). Gitignored. Cite files as `refs/<exact filename>.wav`.

## Reference file names

Renders are named roughly `<Song Title> [(<variant>)] <version>-<take>.wav`. The parenthesised variant is optional and the version part varies: `Ancient Love 1-3.wav`, `Hide and Seek (5.5) 2-1-1.wav`, `Hide and Seek (5.5) V6-3-12.wav`. Docs refer to a render by its version-take (e.g. "the V3-1 reference"). Find one with:

```
ls ost/refs/ | grep -i "hide and seek"
```

The `.m3u` playlists list files by relative name, so they only work while they stay in the same folder as the WAVs.

## Known gaps

- `Truth-or-Dare-*` docs cite `../Alien-Superstar-1.md`, which is not in the repo.
- `Forever-21-V2-1-19-2-ext.md` is empty.
- Older docs label the reference section "Audience Influence Reference". It means Audio Influence.
- Version numbers in some headings don't match their filenames (`Neti-Neti-v3.md` and `Beautiful-Agony-3.md` say v2; `Hide-n-Seek-6.md` says v5).
