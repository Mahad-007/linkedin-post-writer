import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "linkedin-post-writer" / "scripts"))
from check import check  # noqa: E402


class CheckTest(unittest.TestCase):
    def test_approved_post_passes(self):
        fails, _ = check((ROOT / "tests/good.txt").read_text())
        self.assertEqual(fails, [])

    def test_ai_draft_fails(self):
        fails, warns = check((ROOT / "tests/bad.txt").read_text())
        joined = " ".join(fails + warns)
        for word in ("arrows", "bullet", "worth saving", "rule-of-three"):
            self.assertIn(word, joined)

    def test_em_dash_and_link(self):
        fails, _ = check("Big news — we launched. See https://x.co")
        self.assertTrue(any("em dash" in f for f in fails))
        self.assertTrue(any("link" in f for f in fails))

    def test_hashtag_block(self):
        fails, _ = check("We shipped it today. What would you build next?\n\n#a #b #c #d")
        self.assertTrue(any("hashtags" in f for f in fails))

    def test_banned_phrase(self):
        fails, _ = check("Excited to announce our launch. Here's the thing: it works.")
        self.assertTrue(any("banned phrase" in f for f in fails))

    def test_plain_post_is_clean(self):
        fails, warns = check("I quit my job today to work on my app full time.\n\nScary, honestly. "
                             "My mum asked if I'm sure. I'm not, but I'd regret not trying.\n\n"
                             "Anyone else done this? How did the first month go?")
        self.assertEqual(fails, [])
        self.assertEqual(warns, [])


if __name__ == "__main__":
    unittest.main()
