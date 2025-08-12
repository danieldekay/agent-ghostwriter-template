"""Test text utilities."""

from agent_ghostwriter.utils.text_utils import (
    clean_text,
    count_tokens,
    extract_keywords,
    format_list,
    truncate_text,
)


def test_clean_text():
    """Test text cleaning functionality."""
    # Test basic whitespace cleaning
    text = "  Hello    world  \n\n\n  Test  "
    cleaned = clean_text(text)
    assert cleaned == "Hello world\n\nTest"

    # Test line break normalization
    text = "Line 1\r\nLine 2\rLine 3\nLine 4"
    cleaned = clean_text(text)
    assert cleaned == "Line 1\nLine 2\nLine 3\nLine 4"


def test_truncate_text():
    """Test text truncation."""
    text = "This is a long sentence that should be truncated properly."

    # Test basic truncation
    truncated = truncate_text(text, 20)
    assert len(truncated) <= 20
    assert truncated.endswith("...")

    # Test truncation with custom suffix
    truncated = truncate_text(text, 20, " [more]")
    assert truncated.endswith(" [more]")

    # Test text shorter than max length
    short_text = "Short"
    truncated = truncate_text(short_text, 20)
    assert truncated == "Short"


def test_count_tokens():
    """Test token counting."""
    text = "Hello world! This is a test."
    tokens = count_tokens(text)
    assert tokens == 6  # Hello, world, This, is, a, test

    empty_text = ""
    tokens = count_tokens(empty_text)
    assert tokens == 0


def test_extract_keywords():
    """Test keyword extraction."""
    text = "Python is great for development. Python programming is fun and Python is powerful."
    keywords = extract_keywords(text, max_keywords=5)

    assert "python" in keywords  # Should be lowercase
    assert len(keywords) <= 5
    assert keywords[0] == "python"  # Should be most frequent


def test_format_list():
    """Test list formatting."""
    items = ["First item", "Second item", "Third item"]

    # Test bullet format
    bullet_list = format_list(items, "bullet")
    assert "• First item" in bullet_list
    assert "• Second item" in bullet_list

    # Test numbered format
    numbered_list = format_list(items, "numbered")
    assert "1. First item" in numbered_list
    assert "2. Second item" in numbered_list

    # Test comma format
    comma_list = format_list(items, "comma")
    assert comma_list == "First item, Second item, Third item"

    # Test empty list
    empty_list = format_list([], "bullet")
    assert empty_list == ""
