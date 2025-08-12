"""Configuration management for Agent Ghostwriter following SOLID principles."""

from pathlib import Path
from typing import Any, Dict, Optional

import yaml
from pydantic import BaseModel, Field

from .services.config_service import (
    DirectoryManager,
    FileConfigRepository,
    YamlConfigLoader,
)


class Config(BaseModel):
    """Application configuration."""

    # Core settings
    output_format: str = Field(default="markdown", description="Default output format")
    max_tokens: int = Field(default=1000, description="Maximum tokens for generation")
    temperature: float = Field(default=0.7, description="Generation temperature")

    # API settings
    api_base_url: Optional[str] = Field(default=None, description="API base URL")
    api_key: Optional[str] = Field(default=None, description="API key")

    # File paths
    templates_dir: Path = Field(
        default=Path("templates"), description="Templates directory"
    )
    output_dir: Path = Field(default=Path("output"), description="Output directory")

    # Internal
    config_file: Optional[str] = Field(default=None, description="Config file path")

    class Config:
        """Pydantic configuration."""

        extra = "forbid"
        use_enum_values = True

    @classmethod
    def load(cls, config_path: Optional[str] = None) -> "Config":
        """Load configuration from file using dependency injection."""
        config_loader = YamlConfigLoader()
        config_repository = FileConfigRepository()
        directory_manager = DirectoryManager()

        if not config_path:
            # Try default locations
            for default_path in ["config.yaml", "config.yml", ".config.yaml"]:
                if config_repository.exists(default_path):
                    config_path = default_path
                    break

        if config_path and config_repository.exists(config_path):
            data = config_loader.load(config_path)
            if config_loader.validate(data):
                config = cls(**data)
                config.config_file = config_path
                
                # Ensure directories exist using directory manager
                directory_manager.ensure_directory(config.templates_dir)
                directory_manager.ensure_directory(config.output_dir)
                
                return config

        # Return default config
        config = cls()
        directory_manager.ensure_directory(config.templates_dir)
        directory_manager.ensure_directory(config.output_dir)
        return config

    def save(self, config_path: str) -> None:
        """Save configuration to file using dependency injection."""
        config_repository = FileConfigRepository()
        config_data = self.model_dump(exclude={"config_file"}, exclude_unset=True)
        config_repository.save(config_data, config_path)
        self.config_file = config_path

    def ensure_directories(self) -> None:
        """Ensure required directories exist using dependency injection."""
        directory_manager = DirectoryManager()
        directory_manager.ensure_directory(self.templates_dir)
        directory_manager.ensure_directory(self.output_dir)
