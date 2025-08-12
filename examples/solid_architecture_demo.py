"""Example demonstrating SOLID architecture in action."""

import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from agent_ghostwriter.config import Config
from agent_ghostwriter.services import (
    AsyncFileStorage,
    BasicContentValidator,
    ContentGenerationService,
    FileTemplateRepository,
    MarkdownContentFormatter,
    MockLLMClient,
    TemplatePromptProcessor,
)
from agent_ghostwriter.interfaces.content import GenerationRequest


async def demonstrate_solid_architecture():
    """Demonstrate SOLID principles in action."""
    print("🚀 Demonstrating SOLID Architecture!")
    print("=" * 50)

    # Load configuration using dependency injection
    config = Config.load()
    print(f"✅ Configuration loaded: {config.output_format} format")

    # Setup dependencies following Dependency Inversion Principle
    file_storage = AsyncFileStorage()
    template_repository = FileTemplateRepository(config.templates_dir, file_storage)
    
    # Create template to demonstrate functionality
    template_content = """# {prompt}

This is a template for generating content about: {prompt}

Please provide a comprehensive response."""

    await template_repository.save_template("example", template_content)
    print("✅ Example template created")

    # Setup content generation services
    llm_client = MockLLMClient()  # Using mock for demonstration
    prompt_processor = TemplatePromptProcessor(template_repository)
    content_validator = BasicContentValidator()
    content_formatter = MarkdownContentFormatter()

    # Content generation service using Dependency Injection
    content_service = ContentGenerationService(
        llm_client=llm_client,
        prompt_processor=prompt_processor,
        content_validator=content_validator,
        content_formatter=content_formatter,
    )

    print("✅ Content generation service initialized with all dependencies")

    # Demonstrate Single Responsibility Principle
    print("\n📋 Single Responsibility Principle:")
    print("- LLMClient: Handles AI communication")
    print("- PromptProcessor: Manages prompt templates")
    print("- ContentValidator: Validates generated content")
    print("- ContentFormatter: Handles output formatting")

    # Demonstrate Open/Closed Principle
    print("\n🔄 Open/Closed Principle:")
    print("- Can add new LLM providers by implementing ILLMClient")
    print("- Can add new formatters by implementing IContentFormatter")
    print("- Can add new validators by implementing IContentValidator")

    # Generate content using the service
    request = GenerationRequest(
        prompt="Python testing best practices",
        template="example",
        max_tokens=200,
        temperature=0.7,
    )

    print(f"\n🎯 Generating content for: '{request.prompt}'")
    
    try:
        response = await content_service.generate(request)
        print("✅ Content generated successfully!")
        print(f"📊 Metrics: {response.metadata}")
        print(f"📝 Content preview: {response.content[:100]}...")
        
        # Demonstrate Interface Segregation Principle
        print("\n🔌 Interface Segregation Principle:")
        print("- Each service implements only the interfaces it needs")
        print("- No service is forced to depend on unused methods")
        
        # Test different formatters
        formatted_html = content_formatter.format_content(response.content, "html")
        formatted_plain = content_formatter.format_content(response.content, "plain")
        
        print(f"✅ Content formatted to {len(content_formatter.get_supported_formats())} formats")
        
    except Exception as e:
        print(f"❌ Generation failed: {e}")

    # Demonstrate Liskov Substitution Principle
    print("\n🔄 Liskov Substitution Principle:")
    print("- MockLLMClient can be replaced with OpenAILLMClient")
    print("- Any IContentValidator implementation can be substituted")
    print("- Services work with interfaces, not concrete classes")

    # List available templates
    templates = await template_repository.list_templates()
    print(f"\n📁 Available templates: {templates}")

    print("\n🎉 SOLID Architecture demonstration complete!")
    print("=" * 50)


if __name__ == "__main__":
    asyncio.run(demonstrate_solid_architecture())
