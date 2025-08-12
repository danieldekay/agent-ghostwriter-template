"""SOLID-compliant configuration implementations."""

import yaml
from pathlib import Path
from typing import Any, Dict, Optional

from ..interfaces.config import IConfigLoader, IConfigRepository, IDirectoryManager


class YamlConfigLoader:
    """YAML configuration loader implementation."""

    def load(self, source: str) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        path = Path(source)
        if not path.exists():
            return {}
        
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        return data

    def validate(self, data: Dict[str, Any]) -> bool:
        """Validate configuration data structure."""
        # Basic validation - could be enhanced
        return isinstance(data, dict)


class FileConfigRepository:
    """File-based configuration repository."""

    def save(self, config_data: Dict[str, Any], path: str) -> None:
        """Save configuration to YAML file."""
        with open(path, "w", encoding="utf-8") as f:
            yaml.dump(config_data, f, default_flow_style=False, sort_keys=True)

    def load(self, path: str) -> Optional[Dict[str, Any]]:
        """Load configuration from file."""
        path_obj = Path(path)
        if not path_obj.exists():
            return None
        
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)

    def exists(self, path: str) -> bool:
        """Check if configuration file exists."""
        return Path(path).exists()


class DirectoryManager:
    """Directory management implementation."""

    def ensure_directory(self, path: Path) -> None:
        """Ensure directory exists."""
        path.mkdir(parents=True, exist_ok=True)

    def create_structure(self, base_path: Path, structure: Dict[str, Any]) -> None:
        """Create directory structure from dict."""
        for name, content in structure.items():
            path = base_path / name
            if isinstance(content, dict):
                # It's a directory
                self.ensure_directory(path)
                self.create_structure(path, content)
            else:
                # It's a file
                self.ensure_directory(path.parent)
                if content is not None:
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(str(content))
