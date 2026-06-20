from extract_markdown import extract_markdown_images, extract_markdown_links
from textnode import TextNode, TextType

def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        split_nodes = []
        sections = old_node.text.split(delimiter)
        if len(sections) % 2 == 0:
            raise ValueError("Invalid markdown, formatted section not closed")
        for i in range(len(sections)):
            if sections[i] == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(sections[i], TextType.TEXT))
            else:
                split_nodes.append(TextNode(sections[i], text_type))
        new_nodes.extend(split_nodes)
    return new_nodes


def _split_nodes_by_markdown(
    old_nodes: list[TextNode],
    markdown_extractor,
    text_type: TextType,
    markdown_prefix: str,
) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        extracted_markdown = markdown_extractor(old_node.text)
        if not extracted_markdown:
            new_nodes.append(old_node)
            continue

        remaining_text = old_node.text
        for markdown_text, markdown_url in extracted_markdown:
            markdown = f"{markdown_prefix}{markdown_text}]({markdown_url})"
            before_text, remaining_text = remaining_text.split(markdown, 1)
            if before_text:
                new_nodes.append(TextNode(before_text, TextType.TEXT))
            new_nodes.append(TextNode(markdown_text, text_type, markdown_url))

        if remaining_text:
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return new_nodes


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    return _split_nodes_by_markdown(
        old_nodes, extract_markdown_images, TextType.IMAGE, "!["
    )

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    return _split_nodes_by_markdown(
        old_nodes, extract_markdown_links, TextType.LINK, "["
    )