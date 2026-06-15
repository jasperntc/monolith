import unittest
from textnode import TextNode, TextType, text_node_to_html_node

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
        
    def test_neq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)
        
    def test_neq_url(self):
        node = TextNode("This is a text node", TextType.LINK, "url1")
        node2 = TextNode("This is a text node", TextType.LINK, "url2")
        self.assertNotEqual(node, node2)
        
    def test_neq_text(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a different text node", TextType.BOLD)
        self.assertNotEqual(node, node2)
        
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
        
    def test_bold(self):
        node = TextNode("This is a bold text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold text node")
        
    def test_italic(self):
        node = TextNode("This is an italic text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is an italic text node")
        
    def test_code(self):
        node = TextNode("This is a code text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code text node")
        
    def test_link(self):    
        node = TextNode("This is a link text node", TextType.LINK, "url")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link text node")
        self.assertEqual(html_node.props, {"href": "url"})
        
    def test_image(self):
        node = TextNode("This is an image text node", TextType.IMAGE, "url")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, None)
        self.assertEqual(html_node.props, {"src": "url", "alt": "This is an image text node"})
        
    def test_unsupported_text_type(self):
        node = TextNode("This is a text node with unsupported type", "unsupported")
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)
            
    def test_str_link(self):
        node = TextNode("Google", TextType.LINK, "https://www.google.com")
        self.assertEqual(str(node), "[Google](https://www.google.com)")
        
    def test_str_image(self):
        node = TextNode("An image", TextType.IMAGE, "https://www.example.com/image.png")
        self.assertEqual(str(node), "![An image](https://www.example.com/image.png)")
        
    def test_str_bold(self):
        node = TextNode("Bold text", TextType.BOLD)
        self.assertEqual(str(node), "**Bold text**")

    def test_str_italic(self):
        node = TextNode("Italic text", TextType.ITALIC)
        self.assertEqual(str(node), "_Italic text_")
        
    def test_str_code(self):
        node = TextNode("Code text", TextType.CODE)
        self.assertEqual(str(node), "```Code text```")
        
    def test_str_text(self):
        node = TextNode("Plain text", TextType.TEXT)
        self.assertEqual(str(node), "Plain text")

if __name__ == "__main__":
    unittest.main()