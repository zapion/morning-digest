import tempfile
import unittest
from pathlib import Path

import merge_supplement as ms


def page(*urls):
    cards = "\n".join(f'<article class="story">\n<h3><a href="{u}">t</a></h3>\n</article>' for u in urls)
    return f'<html><body>\n  <div class="container">\n    {cards}\n  </div>\n</body>\n</html>'


class MergeTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def write(self, name, *urls):
        (self.root / name).write_text(page(*urls), encoding="utf-8")

    def read(self, name):
        return (self.root / name).read_text(encoding="utf-8")

    def test_appends_only_new_stories_and_is_idempotent(self):
        self.write("2026-12-28-supplement.html", "https://arxiv.org/abs/2612.41450v1")
        self.write("2026-12-29-ai-news-ai.html", "https://a.example/1")
        self.write("2026-12-29-ai-news-streaming.html", "https://a.example/2")
        self.write("2026-12-29-supplement.html", "https://www.a.example/1/?utm_source=x", "https://a.example/2",
                   "https://arxiv.org/html/2612.41450", "https://b.example/item?id=3", "https://b.example/item?id=4")
        self.assertEqual(ms.merge_all(self.root), ["2026-12-29-ai-news-ai.html"])
        merged = self.read("2026-12-29-ai-news-ai.html")
        self.assertIn("補充來源（2 則）", merged)
        self.assertEqual([k for k in ("id=3", "id=4", "41450") if k in merged], ["id=3", "id=4"])
        self.assertTrue(merged.endswith("\n  </div>\n</body>\n</html>"))
        self.assertEqual(ms.merge_all(self.root), [])

    def test_republished_digest_gets_the_block_again_and_updates_replace_it(self):
        self.write("2026-12-29-ai-news-ai.html", "https://a.example/1")
        self.write("2026-12-29-supplement.html", "https://b.example/1")
        ms.merge_all(self.root)
        first = self.read("2026-12-29-ai-news-ai.html")
        self.write("2026-12-29-ai-news-ai.html", "https://a.example/1")
        ms.merge_all(self.root)
        self.assertEqual(self.read("2026-12-29-ai-news-ai.html"), first)
        self.write("2026-12-29-supplement.html", "https://b.example/9")
        ms.merge_all(self.root)
        self.assertNotIn("b.example/1", self.read("2026-12-29-ai-news-ai.html"))

    def test_waits_for_the_digest_and_rejects_unknown_layout(self):
        self.write("2026-12-29-supplement.html", "https://b.example/1")
        self.assertEqual(ms.merge_all(self.root), [])
        with self.assertRaises(ValueError):
            ms.merge("<p>cut off", ["x"])


if __name__ == "__main__":
    unittest.main()
