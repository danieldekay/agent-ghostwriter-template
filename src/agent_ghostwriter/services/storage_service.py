"""SOLID-compliant storage implementations."""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional

import aiofiles

from ..interfaces.storage import (
    ICacheRepository,
    IFileStorage,
    IOutputRepository,
    ITemplateRepository,
)


class AsyncFileStorage:
    """Async file storage implementation."""

    async def read_file(self, path: Path) -> str:
        """Read file content asynchronously."""
        async with aiofiles.open(path, "r", encoding="utf-8") as f:
            return await f.read()

    async def write_file(self, path: Path, content: str) -> None:
        """Write content to file asynchronously."""
        # Ensure directory exists
        path.parent.mkdir(parents=True, exist_ok=True)
        async with aiofiles.open(path, "w", encoding="utf-8") as f:
            await f.write(content)

    async def exists(self, path: Path) -> bool:
        """Check if file exists."""
        return path.exists()

    async def delete_file(self, path: Path) -> None:
        """Delete file."""
        if path.exists():
            path.unlink()

    async def list_files(self, directory: Path, pattern: str = "*") -> List[Path]:
        """List files in directory matching pattern."""
        if not directory.exists():
            return []
        return list(directory.glob(pattern))


class FileTemplateRepository:
    """File-based template repository."""

    def __init__(self, templates_dir: Path, file_storage: AsyncFileStorage) -> None:
        """Initialize with templates directory and file storage."""
        self.templates_dir = templates_dir
        self.file_storage = file_storage
        self._cache: Dict[str, str] = {}

    async def get_template(self, name: str) -> str:
        """Get template content by name."""
        if name in self._cache:
            return self._cache[name]

        template_path = self.templates_dir / f"{name}.md"
        if not await self.file_storage.exists(template_path):
            raise FileNotFoundError(f"Template not found: {name}")

        content = await self.file_storage.read_file(template_path)
        self._cache[name] = content
        return content

    async def save_template(self, name: str, content: str) -> None:
        """Save template content."""
        template_path = self.templates_dir / f"{name}.md"
        await self.file_storage.write_file(template_path, content)
        self._cache[name] = content

    async def list_templates(self) -> List[str]:
        """List available template names."""
        template_files = await self.file_storage.list_files(
            self.templates_dir, "*.md"
        )
        return [f.stem for f in template_files]

    async def delete_template(self, name: str) -> None:
        """Delete template."""
        template_path = self.templates_dir / f"{name}.md"
        await self.file_storage.delete_file(template_path)
        self._cache.pop(name, None)

    async def template_exists(self, name: str) -> bool:
        """Check if template exists."""
        template_path = self.templates_dir / f"{name}.md"
        return await self.file_storage.exists(template_path)


class MemoryCacheRepository:
    """In-memory cache implementation."""

    def __init__(self) -> None:
        """Initialize cache."""
        self._cache: Dict[str, Any] = {}

    async def get(self, key: str) -> Optional[Any]:
        """Get cached value."""
        return self._cache.get(key)

    async def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """Set cached value (TTL not implemented in this simple version)."""
        self._cache[key] = value

    async def delete(self, key: str) -> None:
        """Delete cached value."""
        self._cache.pop(key, None)

    async def clear(self) -> None:
        """Clear all cached values."""
        self._cache.clear()

    async def exists(self, key: str) -> bool:
        """Check if key exists in cache."""
        return key in self._cache


class FileOutputRepository:
    """File-based output repository."""

    def __init__(self, output_dir: Path, file_storage: AsyncFileStorage) -> None:
        """Initialize with output directory and file storage."""
        self.output_dir = output_dir
        self.file_storage = file_storage
        self.metadata_file = output_dir / "output_history.json"

    async def save_output(
        self, content: str, filename: str, format_type: str = "markdown"
    ) -> Path:
        """Save generated content to output file."""
        # Add extension if not present
        if not filename.endswith(f".{format_type}"):
            filename = f"{filename}.{format_type}"

        output_path = self.output_dir / filename
        await self.file_storage.write_file(output_path, content)

        # Update metadata
        await self._update_output_metadata(filename, format_type)

        return output_path

    async def get_output_history(self) -> List[Dict[str, Any]]:
        """Get history of generated outputs."""
        if not await self.file_storage.exists(self.metadata_file):
            return []

        try:
            content = await self.file_storage.read_file(self.metadata_file)
            return json.loads(content)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    async def cleanup_old_outputs(self, max_age_days: int = 30) -> int:
        """Clean up old output files."""
        # Implementation would check file modification times
        # For now, return 0 as placeholder
        return 0

    async def _update_output_metadata(self, filename: str, format_type: str) -> None:
        """Update output metadata file."""
        history = await self.get_output_history()
        
        from datetime import datetime
        entry = {
            "filename": filename,
            "format_type": format_type,
            "created_at": datetime.now().isoformat(),
        }
        
        history.append(entry)
        
        # Keep only last 100 entries
        if len(history) > 100:
            history = history[-100:]

        metadata_content = json.dumps(history, indent=2)
        await self.file_storage.write_file(self.metadata_file, metadata_content)
