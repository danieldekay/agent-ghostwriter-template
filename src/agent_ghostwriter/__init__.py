"""Agent Ghostwriter - AI-powered content generation toolkit."""

__version__ = "0.1.0"
__author__ = "Daniel de Kay"
__email__ = "daniel@kaesmayr.net"
__description__ = "A modern Python project for AI-powered content generation"

from .config import Config
from .core import ContentGenerator

__all__ = ["ContentGenerator", "Config"]
