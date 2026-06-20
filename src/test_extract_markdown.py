import unittest

from extract_markdown import extract_markdown_images, extract_markdown_links


class TestExtractMarkdownImages(unittest.TestCase):
    def test_extract_single_image(self):
        text = "Here is an image ![alt text](https://example.com/image.png)"
        self.assertEqual(
            extract_markdown_images(text),
            [("alt text", "https://example.com/image.png")],
        )

    def test_extract_multiple_images(self):
        text = (
            "![first](https://example.com/1.png) and "
            "![second](https://example.com/2.png)"
        )
        self.assertEqual(
            extract_markdown_images(text),
            [
                ("first", "https://example.com/1.png"),
                ("second", "https://example.com/2.png"),
            ],
        )

    def test_extract_image_with_empty_alt_text(self):
        text = "![](https://example.com/image.png)"
        self.assertEqual(
            extract_markdown_images(text),
            [("", "https://example.com/image.png")],
        )

    def test_extract_image_with_empty_url(self):
        text = "![alt text]()"
        self.assertEqual(
            extract_markdown_images(text),
            [("alt text", "")],
        )

    def test_extract_no_images(self):
        text = "This text has [a link](https://example.com) but no images"
        self.assertEqual(extract_markdown_images(text), [])

    def test_extract_ignores_malformed_image_markdown(self):
        text = "Broken image ![alt text](https://example.com/image.png"
        self.assertEqual(extract_markdown_images(text), [])


class TestExtractMarkdownLinks(unittest.TestCase):
    def test_extract_single_link(self):
        text = "Visit [Boot.dev](https://www.boot.dev)"
        self.assertEqual(
            extract_markdown_links(text),
            [("Boot.dev", "https://www.boot.dev")],
        )

    def test_extract_multiple_links(self):
        text = (
            "Read [docs](https://example.com/docs) or "
            "[blog](https://example.com/blog)"
        )
        self.assertEqual(
            extract_markdown_links(text),
            [
                ("docs", "https://example.com/docs"),
                ("blog", "https://example.com/blog"),
            ],
        )

    def test_extract_no_links(self):
        text = "This text has no markdown links"
        self.assertEqual(extract_markdown_links(text), [])

    def test_extract_ignores_malformed_link_markdown(self):
        text = "Broken [link](https://example.com"
        self.assertEqual(extract_markdown_links(text), [])

    def test_extract_link_with_empty_text(self):
        text = "[](https://example.com)"
        self.assertEqual(
            extract_markdown_links(text),
            [("", "https://example.com")],
        )

    def test_extract_link_with_empty_url(self):
        text = "[docs]()"
        self.assertEqual(
            extract_markdown_links(text),
            [("docs", "")],
        )

    def test_extract_link_with_empty_text_and_url(self):
        text = "[]()"
        self.assertEqual(
            extract_markdown_links(text),
            [("", "")],
        )

    def test_extract_does_not_treat_images_as_links(self):
        text = "Image ![logo](https://example.com/logo.png) and [site](https://example.com)"
        self.assertEqual(
            extract_markdown_links(text),
            [("site", "https://example.com")],
        )


if __name__ == "__main__":
    unittest.main()