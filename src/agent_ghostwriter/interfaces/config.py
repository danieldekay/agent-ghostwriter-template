"""Configuration interfaces following SOLID principles."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Dict, Optional, Protocol

from pydantic import BaseModel


class IConfigLoader(Protocol):
    """Interface for loading configuration from various sources."""

    def load(self, source: str) -> Dict[str, Any]:
        """Load configuration from a source."""
        ...

    def validate(self, data: Dict[str, Any]) -> bool:
        """Validate configuration data."""
        ...


class IConfigRepository(Protocol):
    """Interface for configuration persistence."""

    def save(self, config: BaseModel, path: str) -> None:
        """Save configuration to storage."""
        ...

    def load(self, path: str) -> Optional[Dict[str, Any]]:
        """Load configuration from storage."""
        ...

    def exists(self, path: str) -> bool:
        """Check if configuration exists."""
        ...


class IConfigValidator(Protocol):
    """Interface for configuration validation."""

    def validate(self, config_data: Dict[str, Any]) -> bool:
        """Validate configuration data."""
        ...

    def get_errors(self) -> list[str]:
        """Get validation errors."""
        ...


class IDirectoryManager(Protocol):
    """Interface for directory management."""

    def ensure_directory(self, path: Path) -> None:
        """Ensure directory exists."""
        ...

    def create_structure(self, base_path: Path, structure: Dict[str, Any]) -> None:
        """Create directory structure."""
        ...
