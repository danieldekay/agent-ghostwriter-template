"""Pytest configuration and fixtures."""

from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from agent_ghostwriter.config import Config
from agent_ghostwriter.core import ContentGenerator


@pytest.fixture
def temp_dir():
    """Provide a temporary directory for tests."""
    with TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


@pytest.fixture
def test_config(temp_dir):
    """Provide a test configuration."""
    config = Config(
        templates_dir=temp_dir / "templates",
        output_dir=temp_dir / "output",
        max_tokens=500,
        temperature=0.5,
    )
    config.ensure_directories()
    return config


@pytest.fixture
def content_generator(test_config):
    """Provide a content generator instance."""
    return ContentGenerator(test_config)


@pytest.fixture
def sample_template_content():
    """Provide sample template content."""
    return """# {{ title }}

## Overview
{{ overview }}

## Details
{{ details }}
"""


@pytest.fixture
def sample_prompt():
    """Provide a sample prompt."""
    return "Write about the benefits of modern Python development practices."
