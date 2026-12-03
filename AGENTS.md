# Agent guide

For agents installing or working on [linkedin-post-writer](https://github.com/Mahad-007/linkedin-post-writer).

## Installing for a user

The skill is the folder `skills/linkedin-post-writer/` (a standard `SKILL.md` skill). Copy that folder, not the repo root, into the user's skills directory:

| Agent | User-level folder |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Cursor | `~/.cursor/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| Other Agent Skills runtimes | `~/.agents/skills/` or their documented folder |

Then tell the user to ask for a LinkedIn post in plain words. Don't create `profile.md` without asking; offer it.

## Working on the repo

- Canonical skill: `skills/linkedin-post-writer/SKILL.md` and its `references/`.
- `PROMPT.md` is the same rules as one paste-in prompt; keep it in sync when rules change.
- Run `python -m unittest discover -s tests` before proposing changes.
- Read `CONTRIBUTING.md`. Every new rule needs a reason (a rejected draft or a dated source).
