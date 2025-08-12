"""Tests for SOLID architecture services."""

import pytest
from pathlib import Path
from unittest.mock import AsyncMock, Mock

from src.agent_ghostwriter.services.config_service import (
    YamlConfigLoader,
    FileConfigRepository,
    DirectoryManager,
)
from src.agent_ghostwriter.services.storage_service import (
    AsyncFileStorage,
    FileTemplateRepository,
    MemoryCacheRepository,
)
from src.agent_ghostwriter.services.content_service import (
    MockLLMClient,
    TemplatePromptProcessor,
    BasicContentValidator,
    MarkdownContentFormatter,
    ContentGenerationService,
)
from src.agent_ghostwriter.interfaces.content import GenerationRequest


class TestConfigServices:
    """Test configuration services following SOLID principles."""

    def test_yaml_config_loader_load_existing_file(self, tmp_path):
        """Test YAML config loader with existing file."""
        config_file = tmp_path / "test_config.yaml"
        config_file.write_text("test_key: test_value\nother_key: 42")
        
        loader = YamlConfigLoader()
        data = loader.load(str(config_file))
        
        assert data == {"test_key": "test_value", "other_key": 42}
        assert loader.validate(data) is True

    def test_yaml_config_loader_nonexistent_file(self):
        """Test YAML config loader with nonexistent file."""
        loader = YamlConfigLoader()
        data = loader.load("nonexistent.yaml")
        
        assert data == {}
        assert loader.validate(data) is True

    def test_file_config_repository_save_and_load(self, tmp_path):
        """Test file config repository save and load."""
        config_file = tmp_path / "config.yaml"
        repository = FileConfigRepository()
        
        test_data = {"key1": "value1", "key2": 123}
        repository.save(test_data, str(config_file))
        
        assert repository.exists(str(config_file))
        loaded_data = repository.load(str(config_file))
        assert loaded_data == test_data

    def test_directory_manager_ensure_directory(self, tmp_path):
        """Test directory manager functionality."""
        manager = DirectoryManager()
        test_dir = tmp_path / "test" / "nested" / "path"
        
        manager.ensure_directory(test_dir)
        assert test_dir.exists()
        assert test_dir.is_dir()


class TestStorageServices:
    """Test storage services following SOLID principles."""

    @pytest.mark.asyncio
    async def test_async_file_storage_operations(self, tmp_path):
        """Test async file storage operations."""
        storage = AsyncFileStorage()
        test_file = tmp_path / "test.txt"
        content = "Test content"
        
        # Test write and read
        await storage.write_file(test_file, content)
        assert await storage.exists(test_file)
        
        read_content = await storage.read_file(test_file)
        assert read_content == content
        
        # Test delete
        await storage.delete_file(test_file)
        assert not await storage.exists(test_file)

    @pytest.mark.asyncio
    async def test_memory_cache_repository(self):
        """Test memory cache repository."""
        cache = MemoryCacheRepository()
        
        # Test set and get
        await cache.set("key1", "value1")
        assert await cache.exists("key1")
        assert await cache.get("key1") == "value1"
        
        # Test delete
        await cache.delete("key1")
        assert not await cache.exists("key1")
        assert await cache.get("key1") is None
        
        # Test clear
        await cache.set("key2", "value2")
        await cache.clear()
        assert not await cache.exists("key2")

    @pytest.mark.asyncio
    async def test_file_template_repository(self, tmp_path):
        """Test file template repository."""
        storage = AsyncFileStorage()
        repository = FileTemplateRepository(tmp_path, storage)
        
        # Test save and get template
        template_content = "# Test Template\n{prompt}"
        await repository.save_template("test", template_content)
        
        assert await repository.template_exists("test")
        retrieved_content = await repository.get_template("test")
        assert retrieved_content == template_content
        
        # Test list templates
        templates = await repository.list_templates()
        assert "test" in templates


class TestContentServices:
    """Test content services following SOLID principles."""

    @pytest.mark.asyncio
    async def test_mock_llm_client(self):
        """Test mock LLM client."""
        client = MockLLMClient()
        
        result = await client.generate_text("Test prompt")
        assert "Test prompt" in result
        assert await client.validate_connection() is True

    @pytest.mark.asyncio
    async def test_template_prompt_processor(self, tmp_path):
        """Test template prompt processor."""
        storage = AsyncFileStorage()
        template_repo = FileTemplateRepository(tmp_path, storage)
        processor = TemplatePromptProcessor(template_repo)
        
        # Create test template
        template_content = "Template: {prompt}"
        await template_repo.save_template("test", template_content)
        
        # Test processing with template
        result = await processor.process_prompt("Test prompt", "test")
        assert result == "Template: Test prompt"
        
        # Test processing without template
        result = await processor.process_prompt("Test prompt")
        assert result == "Test prompt"

    def test_basic_content_validator(self):
        """Test basic content validator."""
        validator = BasicContentValidator()
        
        # Test valid content
        valid_content = "This is a good piece of content with sufficient length."
        assert validator.validate_content(valid_content) is True
        
        metrics = validator.get_content_metrics(valid_content)
        assert metrics["word_count"] > 0
        assert metrics["character_count"] > 0
        
        # Test invalid content
        assert validator.validate_content("") is False
        assert validator.validate_content("short") is False
        assert validator.validate_content("Error: something failed") is False

    def test_markdown_content_formatter(self):
        """Test markdown content formatter."""
        formatter = MarkdownContentFormatter()
        
        content = "# Header\nSome **bold** text."
        
        # Test markdown format (should return unchanged)
        result = formatter.format_content(content, "markdown")
        assert result == content
        
        # Test HTML format
        html_result = formatter.format_content(content, "html")
        assert "<h1>Header</h1>" in html_result
        
        # Test plain format
        plain_result = formatter.format_content(content, "plain")
        assert "Header" in plain_result
        assert "**" not in plain_result
        
        # Test supported formats
        formats = formatter.get_supported_formats()
        assert "markdown" in formats
        assert "html" in formats
        assert "plain" in formats

    @pytest.mark.asyncio
    async def test_content_generation_service_integration(self, tmp_path):
        """Test complete content generation service integration."""
        # Setup dependencies
        storage = AsyncFileStorage()
        template_repo = FileTemplateRepository(tmp_path, storage)
        
        llm_client = MockLLMClient()
        prompt_processor = TemplatePromptProcessor(template_repo)
        validator = BasicContentValidator()
        formatter = MarkdownContentFormatter()
        
        # Create service
        service = ContentGenerationService(
            llm_client, prompt_processor, validator, formatter
        )
        
        # Test generation
        request = GenerationRequest(
            prompt="Write about Python testing",
            max_tokens=100,
            temperature=0.7
        )
        
        response = await service.generate(request)
        
        assert len(response.content) > 0
        assert "metadata" in response.model_dump()
        assert response.metadata["word_count"] > 0

    @pytest.mark.asyncio
    async def test_request_validation(self, tmp_path):
        """Test generation request validation."""
        # Setup minimal service
        llm_client = MockLLMClient()
        storage = AsyncFileStorage()
        template_repo = FileTemplateRepository(tmp_path, storage)
        prompt_processor = TemplatePromptProcessor(template_repo)
        validator = BasicContentValidator()
        formatter = MarkdownContentFormatter()
        
        service = ContentGenerationService(
            llm_client, prompt_processor, validator, formatter
        )
        
        # Test valid request
        valid_request = GenerationRequest(prompt="Valid prompt")
        assert await service.validate_request(valid_request) is True
        
        # Test invalid requests
        invalid_request1 = GenerationRequest(prompt="")
        assert await service.validate_request(invalid_request1) is False
        
        invalid_request2 = GenerationRequest(prompt="Valid", max_tokens=-1)
        assert await service.validate_request(invalid_request2) is False
        
        invalid_request3 = GenerationRequest(prompt="Valid", temperature=3.0)
        assert await service.validate_request(invalid_request3) is False
