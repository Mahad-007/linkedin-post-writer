# Contributing

This skill gets better every time someone rejects a draft. The most useful contributions are small and come with a reason.

## What we want

| Contribution | Where | Needs |
|---|---|---|
| A lesson (a draft you rejected and why) | `skills/linkedin-post-writer/references/lessons.md` | the bad line, why it was wrong, the rule |
| A banned phrase or AI tell | `references/voice.md` and `BANNED_PHRASES` in `scripts/check.py` | a real example |
| An approved example | `examples/` | the author's permission, no private details |
| Newer research (algorithm, timing) | `references/research.md` | a date and a source link |
| A translation of the README | `docs/readme/README.<lang>.md` | |
| Support for another agent | `INSTALL.md`, `AGENTS.md` | tested install steps |

## Rules

- Keep the voice rules short. If a rule can't point to a rejected draft or a source, it doesn't go in.
- When rules change, update `PROMPT.md` too.
- No personal data in examples (names of customers, employers, emails) unless it's yours and public.
- Run the tests: `python -m unittest discover -s tests`.

Not sure? Open an issue first. Good first issues are labelled `good first issue`.
