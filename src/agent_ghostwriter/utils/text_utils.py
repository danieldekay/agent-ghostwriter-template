"""Text processing utility functions."""

import re
from typing import List


def clean_text(text: str) -> str:
    """Clean text by removing extra whitespace and normalizing line breaks."""
    # Normalize line breaks
    text = re.sub(r"\r\n|\r", "\n", text)

    # Split into lines and clean each line
    lines = text.split("\n")
    cleaned_lines = []

    for line in lines:
        # Remove extra whitespace within the line and strip
        cleaned_line = re.sub(r"[ \t]+", " ", line).strip()
        cleaned_lines.append(cleaned_line)

    # Join lines back together
    text = "\n".join(cleaned_lines)

    # Remove multiple consecutive newlines
    text = re.sub(r"\n\s*\n\s*\n+", "\n\n", text)

    return text.strip()


def truncate_text(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to maximum length with optional suffix."""
    if len(text) <= max_length:
        return text

    truncated = text[: max_length - len(suffix)]

    # Try to break at word boundary
    last_space = truncated.rfind(" ")
    if last_space > max_length * 0.8:  # If we can break reasonably close to the end
        truncated = truncated[:last_space]

    return truncated + suffix


def count_tokens(text: str) -> int:
    """
    Estimate token count for text.

    This is a simple approximation. For production use,
    consider using a proper tokenizer like tiktoken.
    """
    # Simple approximation: split on whitespace and punctuation
    words = re.findall(r"\b\w+\b", text)
    return len(words)


def extract_keywords(text: str, max_keywords: int = 10) -> List[str]:
    """Extract potential keywords from text."""
    # Simple keyword extraction - split on word boundaries
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())

    # Count word frequency
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1

    # Sort by frequency and return top keywords
    sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
    return [word for word, count in sorted_words[:max_keywords]]


def format_list(items: List[str], style: str = "bullet") -> str:
    """Format a list of items in various styles."""
    if not items:
        return ""

    if style == "bullet":
        return "\n".join(f"• {item}" for item in items)
    elif style == "numbered":
        return "\n".join(f"{i+1}. {item}" for i, item in enumerate(items))
    elif style == "comma":
        return ", ".join(items)
    else:
        return "\n".join(items)
