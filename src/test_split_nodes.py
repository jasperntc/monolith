import unittest
from textnode import TextNode, TextType
from split_nodes import split_nodes_delimiter, split_nodes_image, split_nodes_link

class TestSplitNodesDelimiter(unittest.TestCase):
    
    def test_split_bold_delimiter(self):
        """Test splitting nodes with ** delimiter"""
        node = TextNode("This is **bold** text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)
    
    def test_split_italic_delimiter(self):
        """Test splitting nodes with * delimiter"""
        node = TextNode("This is *italic* text", TextType.TEXT)
        result = split_nodes_delimiter([node], "*", TextType.ITALIC)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)
    
    def test_split_code_delimiter(self):
        """Test splitting nodes with ` delimiter"""
        node = TextNode("This is `code` text", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)
    
    def test_split_multiple_delimiters(self):
        """Test splitting with multiple occurrences of delimiter"""
        node = TextNode("**bold1** and **bold2**", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("bold1", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("bold2", TextType.BOLD),
        ]
        self.assertEqual(result, expected)
    
    def test_split_delimiter_at_start(self):
        """Test delimiter at the start of text"""
        node = TextNode("**bold** text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)
    
    def test_split_delimiter_at_end(self):
        """Test delimiter at the end of text"""
        node = TextNode("text **bold**", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("text ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
        ]
        self.assertEqual(result, expected)
    
    def test_split_only_delimiter(self):
        """Test with only delimiter content"""
        node = TextNode("**bold**", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("bold", TextType.BOLD),
        ]
        self.assertEqual(result, expected)
    
    def test_split_no_delimiter(self):
        """Test with no delimiter present"""
        node = TextNode("plain text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("plain text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_empty_node_list(self):
        """Test with no nodes"""
        result = split_nodes_delimiter([], "**", TextType.BOLD)
        self.assertEqual(result, [])
    
    def test_split_multiple_nodes(self):
        """Test splitting multiple nodes"""
        nodes = [
            TextNode("**bold** text", TextType.TEXT),
            TextNode("more *italic* content", TextType.TEXT),
        ]
        result = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        expected = [
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT),
            TextNode("more *italic* content", TextType.TEXT),
        ]
        self.assertEqual(result, expected)
    
    def test_split_skip_non_normal_type(self):
        """Test that non-NORMAL text types are not split"""
        node = TextNode("**bold** text", TextType.BOLD)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("**bold** text", TextType.BOLD),
        ]
        self.assertEqual(result, expected)

    def test_split_preserves_mixed_node_order(self):
        """Test mixed node types keep their original order"""
        nodes = [
            TextNode("prefix", TextType.TEXT),
            TextNode("existing bold", TextType.BOLD),
            TextNode("**new bold** suffix", TextType.TEXT),
        ]
        result = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        expected = [
            TextNode("prefix", TextType.TEXT),
            TextNode("existing bold", TextType.BOLD),
            TextNode("new bold", TextType.BOLD),
            TextNode(" suffix", TextType.TEXT),
        ]
        self.assertEqual(result, expected)
    
    def test_split_consecutive_delimiters(self):
        """Test consecutive delimiters"""
        node = TextNode("text **** more text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("text ", TextType.TEXT),
            TextNode(" more text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_adjacent_formatted_sections(self):
        """Test adjacent formatted sections with no plain text between"""
        node = TextNode("**bold1****bold2**", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("bold1", TextType.BOLD),
            TextNode("bold2", TextType.BOLD),
        ]
        self.assertEqual(result, expected)
    
    def test_split_empty_text(self):
        """Test with empty text node"""
        node = TextNode("", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = []
        self.assertEqual(result, expected)

    def test_split_raises_for_unclosed_delimiter(self):
        """Test unmatched opening delimiter raises an error"""
        node = TextNode("This is **bold text", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_split_raises_for_unmatched_closing_delimiter(self):
        """Test unmatched closing delimiter raises an error"""
        node = TextNode("This is bold** text", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_split_raises_when_any_node_is_invalid(self):
        """Test invalid markdown in any text node raises an error"""
        nodes = [
            TextNode("plain text", TextType.TEXT),
            TextNode("**broken bold", TextType.TEXT),
        ]
        with self.assertRaises(ValueError):
            split_nodes_delimiter(nodes, "**", TextType.BOLD)

    def test_split_does_not_mutate_input_nodes(self):
        """Test input nodes are left unchanged"""
        node = TextNode("This is **bold** text", TextType.TEXT)
        original_text = node.text
        original_type = node.text_type

        split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(node.text, original_text)
        self.assertEqual(node.text_type, original_type)


class TestSplitNodesImage(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode(
                    "image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"
                ),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_image_at_start(self):
        node = TextNode(
            "![image](https://example.com/image.png) trailing text",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://example.com/image.png"),
                TextNode(" trailing text", TextType.TEXT),
            ],
            split_nodes_image([node]),
        )

    def test_split_image_at_end(self):
        node = TextNode(
            "leading text ![image](https://example.com/image.png)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("leading text ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://example.com/image.png"),
            ],
            split_nodes_image([node]),
        )

    def test_split_images_multiple_nodes(self):
        nodes = [
            TextNode("![first](https://example.com/1.png)", TextType.TEXT),
            TextNode("plain text", TextType.TEXT),
            TextNode("![second](https://example.com/2.png)", TextType.TEXT),
        ]
        self.assertListEqual(
            [
                TextNode("first", TextType.IMAGE, "https://example.com/1.png"),
                TextNode("plain text", TextType.TEXT),
                TextNode("second", TextType.IMAGE, "https://example.com/2.png"),
            ],
            split_nodes_image(nodes),
        )

    def test_split_images_no_matches(self):
        node = TextNode("plain text with [a link](https://example.com)", TextType.TEXT)
        self.assertListEqual([node], split_nodes_image([node]))

    def test_split_images_preserves_non_text_nodes(self):
        node = TextNode(
            "![image](https://example.com/image.png)",
            TextType.IMAGE,
            "https://example.com/image.png",
        )
        self.assertListEqual([node], split_nodes_image([node]))

    def test_split_images_leaves_links_as_text(self):
        node = TextNode(
            "![image](https://example.com/image.png) and [link](https://example.com)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://example.com/image.png"),
                TextNode(" and [link](https://example.com)", TextType.TEXT),
            ],
            split_nodes_image([node]),
        )


class TestSplitNodesLink(unittest.TestCase):
    def test_split_links(self):
        node = TextNode(
            "This is text with a [link](https://i.imgur.com/zjjcJKZ.png) and another [second link](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second link",
                    TextType.LINK,
                    "https://i.imgur.com/3elNhQu.png",
                ),
            ],
            new_nodes,
        )

    def test_split_link_at_start(self):
        node = TextNode(
            "[link](https://example.com) trailing text",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("link", TextType.LINK, "https://example.com"),
                TextNode(" trailing text", TextType.TEXT),
            ],
            split_nodes_link([node]),
        )

    def test_split_link_at_end(self):
        node = TextNode(
            "leading text [link](https://example.com)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("leading text ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://example.com"),
            ],
            split_nodes_link([node]),
        )

    def test_split_links_multiple_nodes(self):
        nodes = [
            TextNode("[first](https://example.com/1)", TextType.TEXT),
            TextNode("plain text", TextType.TEXT),
            TextNode("[second](https://example.com/2)", TextType.TEXT),
        ]
        self.assertListEqual(
            [
                TextNode("first", TextType.LINK, "https://example.com/1"),
                TextNode("plain text", TextType.TEXT),
                TextNode("second", TextType.LINK, "https://example.com/2"),
            ],
            split_nodes_link(nodes),
        )

    def test_split_links_no_matches(self):
        node = TextNode("plain text with ![an image](https://example.com)", TextType.TEXT)
        self.assertListEqual([node], split_nodes_link([node]))

    def test_split_links_preserves_non_text_nodes(self):
        node = TextNode(
            "[link](https://example.com)",
            TextType.LINK,
            "https://example.com",
        )
        self.assertListEqual([node], split_nodes_link([node]))

    def test_split_links_leaves_images_as_text(self):
        node = TextNode(
            "[link](https://example.com) and ![image](https://example.com/image.png)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("link", TextType.LINK, "https://example.com"),
                TextNode(" and ![image](https://example.com/image.png)", TextType.TEXT),
            ],
            split_nodes_link([node]),
        )

        
if __name__ == "__main__":
    unittest.main()