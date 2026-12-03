# Install

## Any agent, one command

```bash
npx skills add Mahad-007/linkedin-post-writer
```

Uses the open [`skills`](https://github.com/vercel-labs/skills) CLI. It asks which agents to install for.

## Claude Code plugin

```
/plugin marketplace add Mahad-007/linkedin-post-writer
/plugin install linkedin-post-writer@linkedin-post-writer
```

## Ask your agent to do it

Paste this into Claude Code, Codex, Cursor or Gemini CLI:

```text
Install the linkedin-post-writer skill from https://github.com/Mahad-007/linkedin-post-writer. Follow the repo's AGENTS.md.
```

## By hand

```bash
git clone https://github.com/Mahad-007/linkedin-post-writer /tmp/lpw
cp -r /tmp/lpw/skills/linkedin-post-writer ~/.claude/skills/   # or ~/.codex/skills, ~/.cursor/skills, ~/.gemini/skills
```

## ChatGPT, Gemini, Claude.ai (no agent)

Copy [`PROMPT.md`](PROMPT.md) into a chat, a Custom GPT, a Gemini Gem or a Claude Project.

## Personalise (optional)

```bash
cd ~/.claude/skills/linkedin-post-writer
cp profile.example.md profile.md   # fill in timezone, audience, voice
```

`profile.md` is gitignored and never leaves your machine.
