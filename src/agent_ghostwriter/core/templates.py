"""Template management for content generation."""

import asyncio
from pathlib import Path
from typing import Dict, Optional

import aiofiles


class TemplateManager:
    """Manages content generation templates."""

    def __init__(self, templates_dir: Path) -> None:
        """Initialize template manager."""
        self.templates_dir = templates_dir
        self._cache: Dict[str, str] = {}

    async def load_template(self, template_name: str) -> str:
        """Load a template from disk or cache."""
        if template_name in self._cache:
            return self._cache[template_name]

        template_path = self.templates_dir / f"{template_name}.md"

        if not template_path.exists():
            raise FileNotFoundError(f"Template not found: {template_name}")

        try:
            async with aiofiles.open(template_path, "r", encoding="utf-8") as f:
                content = await f.read()

            self._cache[template_name] = content
            return content

        except Exception as e:
            raise RuntimeError(f"Failed to load template {template_name}: {e}") from e

    def load_template_sync(self, template_name: str) -> str:
        """Load a template synchronously."""
        return asyncio.run(self.load_template(template_name))

    async def list_templates(self) -> list[str]:
        """List available templates."""
        if not self.templates_dir.exists():
            return []

        templates = []
        for template_file in self.templates_dir.glob("*.md"):
            templates.append(template_file.stem)

        return sorted(templates)

    def create_template(self, name: str, content: str) -> None:
        """Create a new template."""
        self.templates_dir.mkdir(parents=True, exist_ok=True)
        template_path = self.templates_dir / f"{name}.md"

        with open(template_path, "w", encoding="utf-8") as f:
            f.write(content)

        # Update cache
        self._cache[name] = content

    def clear_cache(self) -> None:
        """Clear the template cache."""
        self._cache.clear()
