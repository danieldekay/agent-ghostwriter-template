"""SOLID-compliant content generation implementations."""

import asyncio
from typing import Any, Dict, Optional

import httpx

from ..interfaces.content import (
    GenerationRequest,
    GenerationResponse,
    IContentFormatter,
    IContentGenerator,
    IContentValidator,
    ILLMClient,
    IPromptProcessor,
)
from ..interfaces.storage import ITemplateRepository


class OpenAILLMClient:
    """OpenAI LLM client implementation."""

    def __init__(self, api_key: str, base_url: Optional[str] = None) -> None:
        """Initialize OpenAI client."""
        self.api_key = api_key
        self.base_url = base_url or "https://api.openai.com/v1"
        self.client = httpx.AsyncClient()

    async def generate_text(
        self,
        prompt: str,
        max_tokens: int = 1000,
        temperature: float = 0.7,
        **kwargs: Any,
    ) -> str:
        """Generate text using OpenAI API."""
        headers = {"Authorization": f"Bearer {self.api_key}"}
        
        payload = {
            "model": kwargs.get("model", "gpt-3.5-turbo"),
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
            "temperature": temperature,
        }

        try:
            response = await self.client.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
            )
            response.raise_for_status()
            
            data = response.json()
            return data["choices"][0]["message"]["content"]
        
        except Exception as e:
            raise RuntimeError(f"LLM generation failed: {e}") from e

    async def validate_connection(self) -> bool:
        """Validate LLM connection."""
        try:
            await self.generate_text("test", max_tokens=1)
            return True
        except Exception:
            return False


class MockLLMClient:
    """Mock LLM client for testing."""

    async def generate_text(
        self,
        prompt: str,
        max_tokens: int = 1000,
        temperature: float = 0.7,
        **kwargs: Any,
    ) -> str:
        """Generate mock text."""
        return f"Generated content for: {prompt[:50]}..."

    async def validate_connection(self) -> bool:
        """Always return True for mock."""
        return True


class TemplatePromptProcessor:
    """Template-based prompt processor."""

    def __init__(self, template_repository: ITemplateRepository) -> None:
        """Initialize with template repository."""
        self.template_repository = template_repository

    async def process_prompt(self, prompt: str, template: Optional[str] = None) -> str:
        """Process and enhance prompt with template."""
        if not template:
            return prompt

        try:
            template_content = await self.template_repository.get_template(template)
            return await self.apply_template(prompt, template_content)
        except FileNotFoundError:
            # If template not found, return original prompt
            return prompt

    async def apply_template(self, prompt: str, template_content: str) -> str:
        """Apply template to prompt."""
        # Simple template replacement - could be enhanced with Jinja2
        if "{prompt}" in template_content:
            return template_content.replace("{prompt}", prompt)
        else:
            return f"{template_content}\n\n{prompt}"


class BasicContentValidator:
    """Basic content validation implementation."""

    def validate_content(self, content: str) -> bool:
        """Validate generated content."""
        # Basic validation rules
        if not content or len(content.strip()) < 10:
            return False
        
        # Check for common errors
        if content.lower().startswith("error") or "failed" in content.lower():
            return False
            
        return True

    def get_content_metrics(self, content: str) -> Dict[str, Any]:
        """Get content quality metrics."""
        words = content.split()
        sentences = content.count('.') + content.count('!') + content.count('?')
        
        return {
            "word_count": len(words),
            "character_count": len(content),
            "sentence_count": sentences,
            "avg_words_per_sentence": len(words) / max(sentences, 1),
        }


class MarkdownContentFormatter:
    """Markdown content formatter."""

    def format_content(self, content: str, format_type: str) -> str:
        """Format content to specified type."""
        if format_type.lower() == "markdown":
            return content
        elif format_type.lower() == "html":
            # Basic markdown to HTML conversion
            return self._markdown_to_html(content)
        elif format_type.lower() == "plain":
            # Strip markdown formatting
            return self._markdown_to_plain(content)
        else:
            return content

    def get_supported_formats(self) -> list[str]:
        """Get list of supported formats."""
        return ["markdown", "html", "plain"]

    def _markdown_to_html(self, content: str) -> str:
        """Basic markdown to HTML conversion."""
        # This is a very basic implementation
        lines = content.split('\n')
        html_lines = []
        
        for line in lines:
            if line.startswith('# '):
                html_lines.append(f"<h1>{line[2:]}</h1>")
            elif line.startswith('## '):
                html_lines.append(f"<h2>{line[3:]}</h2>")
            elif line.startswith('### '):
                html_lines.append(f"<h3>{line[4:]}</h3>")
            elif line.strip() == '':
                html_lines.append("<br>")
            else:
                html_lines.append(f"<p>{line}</p>")
        
        return '\n'.join(html_lines)

    def _markdown_to_plain(self, content: str) -> str:
        """Convert markdown to plain text."""
        import re
        # Remove markdown formatting
        content = re.sub(r'^#+\s+', '', content, flags=re.MULTILINE)  # Headers
        content = re.sub(r'\*\*(.*?)\*\*', r'\1', content)  # Bold
        content = re.sub(r'\*(.*?)\*', r'\1', content)  # Italic
        content = re.sub(r'`(.*?)`', r'\1', content)  # Code
        return content


class ContentGenerationService:
    """Main content generation service implementing SOLID principles."""

    def __init__(
        self,
        llm_client: ILLMClient,
        prompt_processor: IPromptProcessor,
        content_validator: IContentValidator,
        content_formatter: IContentFormatter,
    ) -> None:
        """Initialize with dependencies."""
        self.llm_client = llm_client
        self.prompt_processor = prompt_processor
        self.content_validator = content_validator
        self.content_formatter = content_formatter

    async def generate(self, request: GenerationRequest) -> GenerationResponse:
        """Generate content based on request."""
        # Validate request
        if not await self.validate_request(request):
            raise ValueError("Invalid generation request")

        # Process prompt with template
        processed_prompt = await self.prompt_processor.process_prompt(
            request.prompt, request.template
        )

        # Generate content
        content = await self.llm_client.generate_text(
            processed_prompt,
            max_tokens=request.max_tokens or 1000,
            temperature=request.temperature or 0.7,
        )

        # Validate generated content
        if not self.content_validator.validate_content(content):
            raise RuntimeError("Generated content failed validation")

        # Get content metrics
        metrics = self.content_validator.get_content_metrics(content)

        return GenerationResponse(content=content, metadata=metrics)

    async def validate_request(self, request: GenerationRequest) -> bool:
        """Validate generation request."""
        if not request.prompt or len(request.prompt.strip()) < 3:
            return False
        
        if request.max_tokens and request.max_tokens < 1:
            return False
            
        if request.temperature and (request.temperature < 0 or request.temperature > 2):
            return False
            
        return True
