import unittest

from text_to_textnodes import text_to_textnodes
from textnode import TextNode, TextType


class TestTextToTextNodes(unittest.TestCase):
    def test_text_to_textnodes_mixed_markdown(self):
        text = (
            "This is **text** with an _italic_ word and a `code block` "
            "and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode(
                    "obi wan image",
                    TextType.IMAGE,
                    "https://i.imgur.com/fJRm4Vk.jpeg",
                ),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_plain_text(self):
        text = "just plain text"
        self.assertListEqual(
            [TextNode("just plain text", TextType.TEXT)],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_only_bold(self):
        text = "**bold**"
        self.assertListEqual(
            [TextNode("bold", TextType.BOLD)],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_only_image(self):
        text = "![alt](https://example.com/image.png)"
        self.assertListEqual(
            [TextNode("alt", TextType.IMAGE, "https://example.com/image.png")],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_only_link(self):
        text = "[Boot.dev](https://boot.dev)"
        self.assertListEqual(
            [TextNode("Boot.dev", TextType.LINK, "https://boot.dev")],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_code_protects_inner_markdown(self):
        text = "before `**not bold** and _not italic_ and [not link](x)` after"
        self.assertListEqual(
            [
                TextNode("before ", TextType.TEXT),
                TextNode(
                    "**not bold** and _not italic_ and [not link](x)",
                    TextType.CODE,
                ),
                TextNode(" after", TextType.TEXT),
            ],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_multiple_same_type_sections(self):
        text = "**bold1** then **bold2** and _italic1_ then _italic2_"
        self.assertListEqual(
            [
                TextNode("bold1", TextType.BOLD),
                TextNode(" then ", TextType.TEXT),
                TextNode("bold2", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("italic1", TextType.ITALIC),
                TextNode(" then ", TextType.TEXT),
                TextNode("italic2", TextType.ITALIC),
            ],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_raises_for_unclosed_bold(self):
        with self.assertRaises(ValueError):
            text_to_textnodes("This is **broken bold")

    def test_text_to_textnodes_raises_for_unclosed_italic(self):
        with self.assertRaises(ValueError):
            text_to_textnodes("This is _broken italic")

    def test_text_to_textnodes_raises_for_unclosed_code(self):
        with self.assertRaises(ValueError):
            text_to_textnodes("This is `broken code")


if __name__ == "__main__":
    unittest.main()