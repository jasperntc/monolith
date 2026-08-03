from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list[str]:
    """Convert a markdown string into a list of Block objects."""
    return [block.strip() for block in markdown.split("\n\n") if block.strip()]


def _is_ordered_list_block(block: str) -> bool:
    lines = block.split("\n")
    expected_index = 1

    for line in lines:
        marker = f"{expected_index}. "
        if not line.startswith(marker):
            return False
        expected_index += 1

    return True


def _is_unordered_list_block(block: str) -> bool:
    lines = block.split("\n")
    return all(line.startswith("- ") for line in lines)


def _is_quote_block(block: str) -> bool:
    lines = block.split("\n")
    return all(line.startswith(">") for line in lines)


def _is_heading_block(block: str) -> bool:
    first_line = block.split("\n", 1)[0]
    level = 0
    for char in first_line:
        if char == "#":
            level += 1
        else:
            break
    return 1 <= level <= 6 and len(first_line) > level and first_line[level] == " "

def block_to_block_type(block: str) -> BlockType:
    """Determine the type of a block based on its content."""
    if _is_heading_block(block):
        return BlockType.HEADING
    elif block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    elif _is_quote_block(block):
        return BlockType.QUOTE
    elif _is_unordered_list_block(block):
        return BlockType.UNORDERED_LIST
    elif _is_ordered_list_block(block):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH