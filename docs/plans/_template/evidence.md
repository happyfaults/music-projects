# Evidence: <Title>

What was run and what it showed, so each claim in the issue or a commit can be checked. Paste short excerpts, not whole logs. Label each entry with its tier (validated / sourced / pattern-matched).

## Red → green
| AT | Red (failing run) | Green (passing run) | Commit |
|---|---|---|---|
| AT1 | `uv run pytest -k …` → `1 failed: …` | `1 passed` | `abc1234` |

## Mutation checks
For tests added to existing code: what was broken on purpose, and which tests failed.

## Real-data checks
Runs against real docs or `refs/` audio (read-only), with results compared to known values.

## Final suite
`uv run pytest` → `N passed …` (date, sandboxed or not)
