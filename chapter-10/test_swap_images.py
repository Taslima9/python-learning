import tempfile
import unittest
from pathlib import Path

from swap_images import find_html_files, replace_images


class ReplaceImagesTest(unittest.TestCase):
    def test_replaces_tag_and_keeps_rest(self):
        text = '<p>a</p><img src="x.jpg" alt="x"><p>b</p>'
        new, count = replace_images(text)
        self.assertEqual(count, 1)
        self.assertEqual(new, '<p>a</p><img src="placeholder.jpg"><p>b</p>')

    def test_handles_single_quotes_and_extra_attrs(self):
        new, count = replace_images("<IMG SRC='x.jpg' width='10'>")
        self.assertEqual(count, 1)
        self.assertEqual(new, '<img src="placeholder.jpg">')

    def test_no_match(self):
        new, count = replace_images("<p>no images</p>")
        self.assertEqual((new, count), ("<p>no images</p>", 0))


class FindHtmlFilesTest(unittest.TestCase):
    def test_finds_html_case_insensitive(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.html").write_text("<p>a</p>", encoding="utf-8")
            (root / "b.HTML").write_text("<p>b</p>", encoding="utf-8")
            (root / "c.txt").write_text("c", encoding="utf-8")
            self.assertEqual(
                [p.name for p in find_html_files(root)],
                ["a.html", "b.HTML"],
            )


if __name__ == "__main__":
    unittest.main()