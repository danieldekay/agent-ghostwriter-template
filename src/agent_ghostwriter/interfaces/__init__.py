"""Interface definitions for SOLID architecture."""

from .config import IConfigLoader, IConfigRepository
from .content import IContentGenerator, IPromptProcessor
from .storage import IFileStorage, ITemplateRepository

__all__ = [
    "IConfigLoader",
    "IConfigRepository", 
    "IContentGenerator",
    "IPromptProcessor",
    "IFileStorage",
    "ITemplateRepository",
]
