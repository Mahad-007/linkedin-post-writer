<p align="center">
  <img src="assets/banner.png" alt="linkedin-post-writer: LinkedIn posts that don't sound like AI" width="860">
</p>

<p align="center">
  <strong>Your agent writes the post. Nobody can tell it was AI.</strong>
</p>

<p align="center">
  <a href="https://github.com/Mahad-007/linkedin-post-writer/stargazers"><img src="https://img.shields.io/github/stars/Mahad-007/linkedin-post-writer?style=flat-square&color=0a66c2" alt="Stars"></a>
  <a href="https://github.com/Mahad-007/linkedin-post-writer/actions/workflows/test.yml"><img src="https://img.shields.io/github/actions/workflow/status/Mahad-007/linkedin-post-writer/test.yml?style=flat-square&label=tests" alt="Tests"></a>
  <a href="INSTALL.md"><img src="https://img.shields.io/badge/works_with-Claude_Code_·_Codex_·_Cursor_·_Gemini_·_ChatGPT-1d2226?style=flat-square" alt="Works with"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT"></a>
</p>

<p align="center">
  <a href="#install">Install</a> · <a href="#before-and-after">Before and after</a> · <a href="#what-you-get">What you get</a> · <a href="#the-ai-tell-checker">Checker</a> · <a href="#contributing">Contribute</a>
</p>

---

Everyone can spot an AI post now. The arrows. The bullet "lessons". *"Here's what I learned 👇"*. The em dashes. People scroll past, and LinkedIn has cut views of posts it classes as AI slop by about 40%.

**linkedin-post-writer** is an [Agent Skill](https://agentskills.io) that writes the opposite: short, plain, specific posts that read like you typed them on your phone. It also tells you **when to post** for your timezone and **what to do in the first hour**, using dated research and rules learned from real drafts that real people rejected.

## Install

```bash
npx skills add Mahad-007/linkedin-post-writer
```

Or in Claude Code: `/plugin marketplace add Mahad-007/linkedin-post-writer`, then `/plugin install linkedin-post-writer@linkedin-post-writer`.

Or just tell your agent:

```text
Install the linkedin-post-writer skill from https://github.com/Mahad-007/linkedin-post-writer. Follow the repo's AGENTS.md.
```

**No agent?** Paste [`PROMPT.md`](PROMPT.md) into ChatGPT, Gemini or Claude.ai. More options in [INSTALL.md](INSTALL.md).

## Use

Ask in your own words:

> write a LinkedIn post: we got our first paying customer today, photo attached

> make this sound less like AI: *‹paste›*

> I got promoted. write something short and not cringe

## Before and after

The same story (a founder's first paying customer, team eating KFC to celebrate), written twice.

<table>
<tr>
<td width="50%" valign="top">

**❌ What AI writes**

```
Our first paying customer's money
lasted about 40 minutes.
Then it became a KFC bucket. 🍗

No ads. No sales team. No budget.
So I built the sales team instead.

→ finds founders who just launched
→ makes a video of THEIR product

~250 cold emails later:
• 16 replies
• calls on the calendar

What surprised me (the part worth
saving):
1. Personal beats polished, 7% to 3%

#buildinpublic #startups #sales
```

*Rejected: "looks patterned and formalized."*

</td>
<td width="50%" valign="top">

**✅ What this skill writes**

```
Today I got paid by a product. Not a
client project, not a service. A
product I built.

I've done service work for years.
You do the work, you send the
invoice, you get paid. This was
different.

When the payment came in I just
stared at my screen for a bit. Then
I showed the guys and we all lost it
a little.

It's a small amount. Doesn't matter.

So it all went on KFC for the team.
Best Zinger I've ever had.

What did you do with your first sale?
```

*Approved and posted.*

</td>
</tr>
</table>

Full versions in [`examples/`](skills/linkedin-post-writer/examples/).

## What you get

Every time, in this order:

1. **The post**, in a code block ready to copy
2. **A first comment** for your link (links in the post body cost reach)
3. **When to post**, in your timezone, with the reason
4. **2-4 checks**: lines only you can confirm, photo issues (consent, an employer's logo), who to tag

It won't invent backstory, feelings or numbers. If a line needs a fact you didn't give it, it says so.

**Make it yours (optional):** copy `profile.example.md` to `profile.md` in the skill folder and fill in your timezone, audience and voice. It's gitignored and stays on your machine.

## How it works

| File | What it does |
|---|---|
| [`SKILL.md`](skills/linkedin-post-writer/SKILL.md) | The workflow the agent follows |
| [`voice.md`](skills/linkedin-post-writer/references/voice.md) | Human-voice rules and the banned list |
| [`lessons.md`](skills/linkedin-post-writer/references/lessons.md) | Drafts real people rejected, and the rule each one became |
| [`research.md`](skills/linkedin-post-writer/references/research.md) | Feed ranking, timing, images, first hour. Dated and sourced, and it separates what LinkedIn confirms from what marketers guess |
| [`check.py`](skills/linkedin-post-writer/scripts/check.py) | Zero-dependency AI-tell linter |
| [`PROMPT.md`](PROMPT.md) | The whole skill as one paste-in prompt |

## The AI-tell checker

Works on its own, no agent needed:

```bash
python3 skills/linkedin-post-writer/scripts/check.py draft.txt    # or: pbpaste | python3 .../check.py
```

```
FAIL arrows found: write sentences
FAIL 2 bullet/numbered lines: use plain paragraphs
FAIL banned phrase: 'the part worth saving'
WARN rule-of-three fragments: 'No ads. No sales team. No budget.'
```

It checks em dashes, arrows, bullets, links in the body, hashtag and emoji count, banned phrases, markdown, length, the opening line (mobile cuts at ~140 characters), broetry and rule-of-three rhythm. It exits 1 on any FAIL.

## FAQ

**Will people know I used AI?** The point is that the post contains only your facts, in plain words, with none of the patterns people look for. Read it once out loud before posting and swap any word that isn't yours.

**Does it post for me?** No. It writes the draft. Automating LinkedIn gets accounts restricted.

**Only LinkedIn?** It's tuned for LinkedIn, but the voice rules work for X, Threads and newsletters too.

## Contributing

The skill gets better every time someone rejects a draft. The easiest ways to help:

- [Share a lesson](https://github.com/Mahad-007/linkedin-post-writer/issues/new?template=lesson.yml): a draft you rejected and why
- [Report an AI tell](https://github.com/Mahad-007/linkedin-post-writer/issues/new?template=ai-tell.yml) the checker misses
- Translate the README, add an agent, or update the research with a dated source

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Star history

<a href="https://star-history.com/#Mahad-007/linkedin-post-writer&Date">
  <img src="https://api.star-history.com/svg?repos=Mahad-007/linkedin-post-writer&type=Date" alt="Star history" width="600">
</a>

## Author

Built by [Mahad](https://github.com/Mahad-007) while writing his own posts. He also makes [Launch Videos](https://launchvideos.app): launch videos built from your real product.

If this saved you from posting another *"Here's what I learned 👇"*, a ⭐ helps other people find it.

MIT licensed.
