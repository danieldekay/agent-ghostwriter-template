"""Storage interfaces following SOLID principles."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Dict, List, Optional, Protocol


class IFileStorage(Protocol):
    """Interface for file storage operations."""

    async def read_file(self, path: Path) -> str:
        """Read file content."""
        ...

    async def write_file(self, path: Path, content: str) -> None:
        """Write content to file."""
        ...

    async def exists(self, path: Path) -> bool:
        """Check if file exists."""
        ...

    async def delete_file(self, path: Path) -> None:
        """Delete file."""
        ...

    async def list_files(self, directory: Path, pattern: str = "*") -> List[Path]:
        """List files in directory matching pattern."""
        ...


class ITemplateRepository(Protocol):
    """Interface for template storage and retrieval."""

    async def get_template(self, name: str) -> str:
        """Get template content by name."""
        ...

    async def save_template(self, name: str, content: str) -> None:
        """Save template content."""
        ...

    async def list_templates(self) -> List[str]:
        """List available template names."""
        ...

    async def delete_template(self, name: str) -> None:
        """Delete template."""
        ...

    async def template_exists(self, name: str) -> bool:
        """Check if template exists."""
        ...


class ICacheRepository(Protocol):
    """Interface for caching operations."""

    async def get(self, key: str) -> Optional[Any]:
        """Get cached value."""
        ...

    async def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """Set cached value with optional TTL."""
        ...

    async def delete(self, key: str) -> None:
        """Delete cached value."""
        ...

    async def clear(self) -> None:
        """Clear all cached values."""
        ...

    async def exists(self, key: str) -> bool:
        """Check if key exists in cache."""
        ...


class IOutputRepository(Protocol):
    """Interface for output file management."""

    async def save_output(
        self, content: str, filename: str, format_type: str = "markdown"
    ) -> Path:
        """Save generated content to output file."""
        ...

    async def get_output_history(self) -> List[Dict[str, Any]]:
        """Get history of generated outputs."""
        ...

    async def cleanup_old_outputs(self, max_age_days: int = 30) -> int:
        """Clean up old output files, return count of deleted files."""
        ...
