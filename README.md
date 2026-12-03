# linkedin-post-writer

**An agent skill that writes LinkedIn posts that don't sound like AI.**

Everyone can spot an AI post now: the arrows, the bullet lessons, the "Here's what I learned 👇", the em dashes. People scroll past them, and LinkedIn has cut views of what it classes as AI slop by about 40%.

This skill writes the opposite: short, plain, specific posts that read like you typed them on your phone. It also tells you **when to post** and **what to do in the first hour**, using dated research and lessons from real rejected drafts.

Works with **Claude Code, Codex, Cursor, Gemini CLI, OpenCode** and any agent that reads `SKILL.md`. No agent? There's a [paste-in prompt](PROMPT.md) for ChatGPT, Gemini or Claude.ai.

## Before and after

The same story (first paying customer, team eating KFC), written twice.

**What AI writes** (rejected: "looks patterned and formalized"):

```
Our first paying customer's money lasted about 40 minutes.
Then it became a KFC bucket. 🍗

No ads. No sales team. No budget.
So I built the sales team instead.
→ finds founders who just launched...
→ makes a short video of THEIR product...
~250 cold emails later:
• 16 replies
What surprised me (the part worth saving):
1. A video made for them beat our best generic sample, 7% to 3%...
#buildinpublic #startups #salesautomation
```

**What this skill writes** (approved and posted):

```
Today I got paid by a product. Not a client project, not a service. A product I built.

I've done service work for years. You do the work, you send the invoice, you get paid. This was different. Someone found Launch Videos, liked what it made for them, and paid for it. No call where I convinced anyone, no proposal.

When the payment came in I just stared at my screen for a bit. Then I showed the guys and we all lost it a little.

...

So it all went on KFC for the team. Best Zinger I've ever had.

If you've ever had your first sale from something you built, you know exactly how this feels. What did you do with yours?
```

Full versions in [`examples/`](examples/).

## Install

**Any agent, one command** (uses the open [`skills`](https://github.com/vercel-labs/skills) CLI):

```bash
npx skills add Mahad-007/linkedin-post-writer
```

**Or by hand:** clone it into your agent's skills folder.

| Agent | Folder |
|---|---|
| Claude Code | `~/.claude/skills/` (or `.claude/skills/` in a project) |
| Codex | `~/.codex/skills/` |
| Cursor | `~/.cursor/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| Others | wherever your agent reads `SKILL.md` folders (often `.agents/skills/`) |

```bash
git clone https://github.com/Mahad-007/linkedin-post-writer ~/.claude/skills/linkedin-post-writer
```

**No agent:** copy [`PROMPT.md`](PROMPT.md) into ChatGPT, a Custom GPT, a Gemini Gem or a Claude Project.

## Use

Just ask, in your own words:

> write a LinkedIn post: we got our first paying customer today, here's the photo

> make this post sound less like AI: <paste>

> I got promoted, write something short and not cringe

You get the post (ready to copy), a first comment for your link, the best time to post in your timezone, and a few checks (lines only you can confirm, photo issues, who to tag).

**Make it yours (optional):** copy `profile.example.md` to `profile.md` and fill in your timezone, audience and voice. It's gitignored, so it stays on your machine.

## What's inside

| File | What it does |
|---|---|
| [`SKILL.md`](SKILL.md) | The workflow the agent follows |
| [`references/voice.md`](references/voice.md) | Human-voice rules and the banned list |
| [`references/lessons.md`](references/lessons.md) | Real drafts people rejected, and the rule each became |
| [`references/research.md`](references/research.md) | How the feed ranks posts, when to post, images, first hour. Dated, with sources, and separating what LinkedIn confirms from what marketers guess |
| [`scripts/check.py`](scripts/check.py) | Zero-dependency linter that flags AI tells |
| [`PROMPT.md`](PROMPT.md) | The whole skill as one paste-in prompt |

### The AI-tell checker

```bash
python3 scripts/check.py draft.txt     # or: pbpaste | python3 scripts/check.py
```

```
FAIL arrows found: write sentences
FAIL 2 bullet/numbered lines: use plain paragraphs
FAIL banned phrase: 'the part worth saving'
WARN rule-of-three fragments: 'No ads. No sales team. No budget.'
```

It checks em dashes, arrows, bullets, links in the body, hashtag count, emoji count, banned phrases, markdown, length, a long opening, broetry and rule-of-three rhythm. It exits 1 on any FAIL, so you can use it in scripts.

## Contributing

The skill gets better with every draft someone rejects. Most welcome:

- **A lesson:** a draft you rejected, why, and the rule → `references/lessons.md`
- **A banned phrase** you keep seeing → `references/voice.md` and `BANNED_PHRASES` in `scripts/check.py`
- **An approved example** (with permission) → `examples/`
- **Newer research** with a date and source → `references/research.md`

Run `python -m unittest discover -s tests` before opening a PR.

## Author

Built by [Mahad](https://github.com/Mahad-007) while writing his own posts. He also makes [Launch Videos](https://launchvideos.app): launch videos built from your real product.

If this saved you from posting another "Here's what I learned 👇", a ⭐ helps other people find it.

MIT licensed.
