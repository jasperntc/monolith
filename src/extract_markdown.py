import re

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    """Extract markdown image syntax from text and return a list of (alt_text, url) tuples."""
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    """Extract markdown link syntax from text and return a list of (link_text, url) tuples."""
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches