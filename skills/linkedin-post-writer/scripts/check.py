#!/usr/bin/env python3
"""Flag AI tells and LinkedIn mistakes in a draft post.

Usage: python3 -I scripts/check.py draft.txt   (or pipe the text on stdin)
Exit code 1 if any FAIL.
"""
import re
import sys

BANNED_PHRASES = [
    "here's the thing", "here's what i learned", "let that sink in", "game-changer", "game changer",
    "the part worth saving", "what i learned", "lessons learned", "key takeaways", "in today's",
    "fast-paced", "unlock", "leverage", "delve", "journey", "humbled and honored", "thrilled to announce",
    "excited to announce", "not just", "it's not about", "agree?", "thoughts?", "comment yes",
    "like if you agree", "the first one is always", "game has changed", "buckle up", "spoiler:",
]


def check(text):
    fails, warns = [], []
    lines = [l for l in text.splitlines()]
    nonblank = [l for l in lines if l.strip()]
    low = text.lower()

    if "—" in text or " -- " in text:
        fails.append("em dash found: use a full stop or comma")
    if re.search(r"[→⇒➡]|->", text):
        fails.append("arrows found: write sentences")
    bullets = [l for l in nonblank if re.match(r"\s*([•\-\*]|\d+[.)])\s", l)]
    if bullets:
        fails.append(f"{len(bullets)} bullet/numbered lines: use plain paragraphs")
    if re.search(r"https?://|www\.", text):
        fails.append("link in the post body: move it to the first comment")
    tags = re.findall(r"(?<!\w)#\w+", text)
    if len(tags) > 3:
        fails.append(f"{len(tags)} hashtags: 0-3 at most")
    elif tags:
        warns.append(f"{len(tags)} hashtags: fine, but zero is also fine")
    for p in BANNED_PHRASES:
        if p in low:
            fails.append(f"banned phrase: '{p}'")
    if "**" in text or re.search(r"^#+\s", text, re.M):
        fails.append("markdown bold/headers: LinkedIn shows them raw")

    emoji = re.findall(r"[\U0001F300-\U0001FAFF☀-➿]", text)
    if len(emoji) > 1:
        warns.append(f"{len(emoji)} emoji: one at most")
    if len(text) > 3000:
        fails.append(f"{len(text)} chars: LinkedIn limit is 3000")
    elif len(text) > 1800:
        warns.append(f"{len(text)} chars: long; tighten if it isn't earning it")

    first = text.strip().split("\n\n")[0]
    if len(first) > 210:
        warns.append(f"opening is {len(first)} chars: mobile shows ~140 before '...see more'")

    paras = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    single = sum(1 for p in paras if len(re.findall(r"[.!?](\s|$)", p)) <= 1)
    if len(paras) >= 6 and single / len(paras) > 0.7:
        warns.append("mostly one-sentence paragraphs (broetry): merge some")
    triples = re.findall(r"(?:\b[\w']+(?: [\w']+){0,3}\. ){2}[\w']+(?: [\w']+){0,3}\.", text)
    if triples:
        warns.append(f"rule-of-three fragments: {triples[0]!r}")
    if not text.strip().endswith("?"):
        warns.append("no closing question: consider one genuine question")
    return fails, warns


def main():
    text = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
    fails, warns = check(text)
    for f in fails:
        print("FAIL", f)
    for w in warns:
        print("WARN", w)
    if not fails and not warns:
        print("OK")
    print(f"({len(text)} chars)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
