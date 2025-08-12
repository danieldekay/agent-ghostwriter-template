"""Content generation interfaces following SOLID principles."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Protocol

from pydantic import BaseModel


class GenerationRequest(BaseModel):
    """Request model for content generation."""

    prompt: str
    template: Optional[str] = None
    max_tokens: Optional[int] = None
    temperature: Optional[float] = None


class GenerationResponse(BaseModel):
    """Response model for content generation."""

    content: str
    metadata: Dict[str, Any] = {}


class IContentGenerator(Protocol):
    """Interface for content generation."""

    async def generate(self, request: GenerationRequest) -> GenerationResponse:
        """Generate content based on request."""
        ...

    async def validate_request(self, request: GenerationRequest) -> bool:
        """Validate generation request."""
        ...


class IPromptProcessor(Protocol):
    """Interface for prompt processing."""

    async def process_prompt(self, prompt: str, template: Optional[str] = None) -> str:
        """Process and enhance prompt."""
        ...

    async def apply_template(self, prompt: str, template_content: str) -> str:
        """Apply template to prompt."""
        ...


class ILLMClient(Protocol):
    """Interface for LLM communication."""

    async def generate_text(
        self,
        prompt: str,
        max_tokens: int = 1000,
        temperature: float = 0.7,
        **kwargs: Any,
    ) -> str:
        """Generate text using LLM."""
        ...

    async def validate_connection(self) -> bool:
        """Validate LLM connection."""
        ...


class IContentValidator(Protocol):
    """Interface for content validation."""

    def validate_content(self, content: str) -> bool:
        """Validate generated content."""
        ...

    def get_content_metrics(self, content: str) -> Dict[str, Any]:
        """Get content quality metrics."""
        ...


class IContentFormatter(Protocol):
    """Interface for content formatting."""

    def format_content(self, content: str, format_type: str) -> str:
        """Format content to specified type."""
        ...

    def get_supported_formats(self) -> list[str]:
        """Get list of supported formats."""
        ...
