from htmlnode import LeafNode, ParentNode
from markdown_to_blocks import BlockType, block_to_block_type, markdown_to_blocks
from text_to_textnodes import text_to_textnodes
from textnode import text_node_to_html_node


def text_to_children(text):
    return [text_node_to_html_node(node) for node in text_to_textnodes(text)]


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.HEADING:
            level = block.split(" ", 1)[0].count("#")
            content = block[level + 1 :].strip()
            children.append(ParentNode(f"h{level}", text_to_children(content)))
        elif block_type == BlockType.CODE:
            code_content = block[4:-3]
            children.append(ParentNode("pre", [LeafNode("code", code_content)]))
        elif block_type == BlockType.QUOTE:
            content = "\n".join(line[1:].strip() for line in block.split("\n"))
            children.append(ParentNode("blockquote", text_to_children(content)))
        elif block_type == BlockType.UNORDERED_LIST:
            list_items = []
            for line in block.split("\n"):
                item_text = line[2:].strip()
                list_items.append(ParentNode("li", text_to_children(item_text)))
            children.append(ParentNode("ul", list_items))
        elif block_type == BlockType.ORDERED_LIST:
            list_items = []
            for line in block.split("\n"):
                item_text = line.split(". ", 1)[1].strip()
                list_items.append(ParentNode("li", text_to_children(item_text)))
            children.append(ParentNode("ol", list_items))
        else:
            paragraph = " ".join(block.split("\n"))
            children.append(ParentNode("p", text_to_children(paragraph)))

    return ParentNode("div", children)
