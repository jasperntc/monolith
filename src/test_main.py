import unittest

from main import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title_simple_h1(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_strips_whitespace(self):
        markdown = "#   Hello Tolkien Fan Club   \n\nParagraph"
        self.assertEqual(extract_title(markdown), "Hello Tolkien Fan Club")

    def test_extract_title_finds_h1_among_other_content(self):
        markdown = "Some intro\n\n## Not the title\n# Real Title\n"
        self.assertEqual(extract_title(markdown), "Real Title")

    def test_extract_title_raises_without_h1(self):
        markdown = "## Subtitle only\n\nNo top-level heading"
        with self.assertRaises(ValueError):
            extract_title(markdown)


if __name__ == "__main__":
    unittest.main()
