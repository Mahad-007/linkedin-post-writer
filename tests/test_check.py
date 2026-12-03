import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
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


if __name__ == "__main__":
    unittest.main()
