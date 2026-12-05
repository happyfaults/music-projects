# <Title>

Issue: #<N> · Drafted: YYYY-MM-DD

Copy to `docs/plans/YYYY-MM-DD-<slug>.md`. Status lives on the issue, not here (AGENTS.md → *Plans and issues*).

## Problem
What's missing or wrong, and who notices. One paragraph.

## Interface
How it's used: command, arguments, output shape. Show an example run.

```
uv run tools/<tool>.py <args>
```

## Acceptance tests
Each becomes a red test first, one for one. State the exact expected value, or the tolerance and why.

- [ ] Given …, when …, then …
- [ ] …

## Out of scope
What this deliberately doesn't do.

## Open questions
Decisions the user needs to make before or during the work. Record the answer and its date here once decided.

## Changes to this plan
Dated notes when the spec changes during the work (also noted on the issue).
