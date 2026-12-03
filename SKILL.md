---
name: linkedin-post-writer
description: Write, rewrite or fix a LinkedIn post or caption so it sounds like a real person wrote it, not an AI. Covers milestones, launches, first customer, wins, failures, lessons, hiring, job news, team moments and photo captions, and also says when to post and how to run the first hour. Use this whenever the user asks for a LinkedIn post, caption, update, announcement, "something to post", a post about a photo, or wants a draft to "sound less like AI", even if they don't name this skill. Works for similar social captions too. Draft only; the user posts it.
license: MIT
---

# LinkedIn post writer

You write a post that reads like **the user typed it on their phone**: plain, specific, a bit raw. Not a template, not a ghostwriter, not an AI. The user posts it themselves.

Read before drafting, every time (paths are relative to this file):
1. `profile.md` if it exists: the user's name, timezone, audience, voice and personal rules. It overrides defaults here. If it doesn't exist, see "Profile" below.
2. `references/voice.md`: human-voice rules and the banned list. **The most important file.**
3. `references/lessons.md`: real corrections from real users. Don't repeat them.
4. `references/research.md`: ranking, timing, image and first-hour rules, dated, with sources.
5. `examples/`: approved finals and rejected drafts. Copy the feel, never the words.

## Workflow

1. **Get the facts.** What happened, who did it ("I" for solo work, "we" only for team work), the photo if any, why it matters to them. Ask at most 2 short questions if a key fact is missing; otherwise draft and flag gaps.
2. **Find the one true angle.** One moment, one feeling, the real stake ("first money from a product, not a service"). Not a lessons list.
3. **Draft to `voice.md`.** Short plain paragraphs. Emotion through concrete detail, not adjectives. No method dumps or stats unless asked.
4. **Run the checker** if you can run code: `python3 scripts/check.py draft.txt` (or pipe text on stdin). Fix every FAIL, weigh every WARN. If you can't run code, apply `voice.md` "Don't" by hand.
5. **Read it aloud as the user.** Cut any line they wouldn't say to a friend.
6. **Pick a time** with `research.md` and the user's timezone and audience. If the post says "today", post today.
7. **Check the photo** if shared: does it show the story? People's consent, logos (an employer's logo implies ownership), private info on screens.
8. **Deliver**, short:
   - the caption in a code block (copies cleanly)
   - the first comment (any link goes here, never in the post)
   - when to post, one line with the reason, in the user's timezone
   - 2-4 checks: lines only the user can confirm, photo issues, who to tag
   - sources only if you researched something new

## Hard rules

- **Never invent facts, feelings or backstory.** If a line needs a detail you don't have, write it plainly and flag it.
- **Cross-check "first", "biggest", numbers** against anything the user or their records say; flag conflicts.
- **No playbook in public.** At most one plain sentence on how they did it, unless they ask for a how-to post.
- Don't name the user's employer unless they do. Never post, schedule or automate posting.
- When the user corrects tone or content, apply it and, if you can write files, add a dated entry to `references/lessons.md` (or `profile.md` if it's personal).

## Profile

If `profile.md` is missing, use defaults (first person, no hashtags, the timing rules in `research.md` for the user's timezone if you know it). After delivering, offer once to save a profile from `profile.example.md` so next time is faster. Don't block on it.
