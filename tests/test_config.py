"""Test configuration module."""

from pathlib import Path

import pytest

from agent_ghostwriter.config import Config


def test_default_config():
    """Test default configuration values."""
    config = Config()

    assert config.output_format == "markdown"
    assert config.max_tokens == 1000
    assert config.temperature == 0.7
    assert config.templates_dir == Path("templates")
    assert config.output_dir == Path("output")


def test_config_with_custom_values():
    """Test configuration with custom values."""
    config = Config(
        output_format="html",
        max_tokens=500,
        temperature=0.5,
        templates_dir=Path("custom_templates"),
        output_dir=Path("custom_output"),
    )

    assert config.output_format == "html"
    assert config.max_tokens == 500
    assert config.temperature == 0.5
    assert config.templates_dir == Path("custom_templates")
    assert config.output_dir == Path("custom_output")


def test_ensure_directories(temp_dir):
    """Test directory creation."""
    config = Config(
        templates_dir=temp_dir / "templates",
        output_dir=temp_dir / "output",
    )

    assert not config.templates_dir.exists()
    assert not config.output_dir.exists()

    config.ensure_directories()

    assert config.templates_dir.exists()
    assert config.output_dir.exists()


def test_config_validation():
    """Test configuration validation."""
    # Test valid configuration
    config = Config(max_tokens=100)
    assert config.max_tokens == 100

    # Test temperature bounds (Pydantic should handle this)
    config = Config(temperature=0.0)
    assert config.temperature == 0.0

    config = Config(temperature=1.0)
    assert config.temperature == 1.0
