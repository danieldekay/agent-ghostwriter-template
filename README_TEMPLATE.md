# Agent Ghostwriter Template

🚀 **Modern Python SOLID Architecture Template**

A comprehensive Python project template featuring SOLID architecture, dependency injection, async operations, parallel testing, and AI-ready setup. Perfect for building scalable Python applications with modern best practices.

## ✨ Template Features

- **Complete SOLID Architecture**: All five principles implemented with real examples
- **Dependency Injection**: Full DI container with singleton, factory, and transient patterns
- **Modern Python**: Python 3.12+ with Poetry dependency management
- **Async/Await**: Built for modern async programming patterns
- **Parallel Testing**: pytest with pytest-xdist for fast test execution (8 workers)
- **Code Quality**: Black, isort, Ruff 0.5.7+, mypy integration
- **CLI Interface**: Click with Rich terminal output
- **Configuration**: Pydantic models with YAML/JSON support
- **Semantic Versioning**: Automated release script with version bumping
- **AI Integration**: Ready for LLM/AI service integration
- **Template Tools**: Setup and customization scripts included

## 🚀 Quick Start

### Use This Template

1. **Click "Use this template"** → **"Create a new repository"**
2. **Clone your new repository**:
   ```bash
   git clone https://github.com/yourusername/your-project.git
   cd your-project
   ```
3. **Run the setup script**:
   ```bash
   ./scripts/setup.sh --customize
   ```
4. **Start developing**:
   ```bash
   poetry shell
   poetry run pytest -v
   ```

### Manual Setup (Alternative)

```bash
# Clone this template
git clone https://github.com/danieldekay/agent-ghostwriter-template.git my-project
cd my-project

# Checkout the clean template
git checkout template

# Remove template git history and start fresh
rm -rf .git
git init
git add .
git commit -m "feat: initial project from template"

# Set up Poetry environment
poetry install
poetry shell

# Run tests to verify setup
poetry run pytest -v
```

## 📁 Template Structure

```
├── src/your_package/              # Main package with SOLID architecture
│   ├── interfaces/                # Protocol definitions (DIP)
│   │   ├── config.py             # Configuration interfaces
│   │   ├── content.py            # Content generation interfaces
│   │   └── storage.py            # Storage interfaces
│   ├── services/                  # Concrete implementations (OCP, LSP)
│   │   ├── config_service.py     # Configuration services
│   │   ├── content_service.py    # Content generation services
│   │   └── storage_service.py    # Storage services
│   ├── core/                      # Core business logic
│   │   ├── di_container.py       # Dependency injection container
│   │   ├── generator.py          # Main content generator
│   │   └── templates.py          # Template management
│   ├── utils/                     # Utility functions (SRP)
│   │   ├── file_utils.py         # File operations
│   │   └── text_utils.py         # Text processing
│   ├── config.py                 # Configuration management
│   └── __main__.py               # CLI entry point
├── tests/                         # Comprehensive test suite
│   ├── test_solid_architecture.py # SOLID principles tests
│   ├── test_config.py            # Configuration tests
│   └── test_utils.py             # Utility tests
├── scripts/                       # Automation scripts
│   ├── release.sh                # Semantic versioning script
│   └── setup.sh                  # Template setup script
├── .github/                       # GitHub configuration
│   ├── instructions/             # GitHub Copilot instructions
│   └── prompts/                  # Reusable prompts
├── docs/                         # Documentation
├── templates/                    # Content templates
├── examples/                     # Usage examples
├── TEMPLATE.md                   # Template documentation
├── .env.template                 # Environment configuration template
└── pyproject.toml               # Poetry configuration
```

## 🏗️ SOLID Architecture Demonstration

This template showcases all five SOLID principles:

### Single Responsibility Principle (SRP)
- **Configuration**: `IConfigLoader`, `IConfigRepository` - Handle configuration loading/saving
- **Content**: `IContentGenerator`, `ILLMClient` - Manage content generation
- **Storage**: `IFileStorage`, `ITemplateRepository` - Handle file operations

### Open/Closed Principle (OCP)
- **Extensible**: Add new LLM providers without modifying existing code
- **Interfaces**: Define contracts for new implementations
- **Plugin Architecture**: Easy to add new functionality via interfaces

### Liskov Substitution Principle (LSP)
- **Interchangeable**: `OpenAILLMClient` and `MockLLMClient` both implement `ILLMClient`
- **Consistent Behavior**: All implementations follow the same contract
- **Polymorphism**: Use any implementation through the interface

### Interface Segregation Principle (ISP)
- **Focused Interfaces**: Small, specific interfaces rather than large monolithic ones
- **Client Needs**: Interfaces designed around client requirements
- **Minimal Dependencies**: Clients depend only on methods they use

### Dependency Inversion Principle (DIP)
- **Abstractions**: High-level modules depend on interfaces, not concrete classes
- **Dependency Injection**: DI container manages object creation and dependencies
- **Testability**: Easy to mock dependencies for testing

## 🛠️ Development Features

### Code Quality Tools
```bash
# Format code
poetry run black .
poetry run isort .

# Lint code (Ruff 0.5.7+)
poetry run ruff check .

# Type checking
poetry run mypy src/

# Run all quality checks
poetry run pytest && poetry run mypy src/ && poetry run ruff check .
```

### Parallel Testing
```bash
# Run tests in parallel (8 workers)
poetry run pytest -v

# Specific test categories
poetry run pytest -m unit -v
poetry run pytest -m integration -v

# With coverage
poetry run pytest --cov=src --cov-report=html
```

### Semantic Versioning
```bash
# Automated version bumping
./scripts/release.sh patch    # 0.0.0 -> 0.0.1
./scripts/release.sh minor    # 0.0.0 -> 0.1.0
./scripts/release.sh major    # 0.0.0 -> 1.0.0
./scripts/release.sh prerelease # 0.0.0 -> 0.0.1-alpha.1

# Preview changes
./scripts/release.sh patch --dry-run
```

## 🎯 Perfect For

- **AI/LLM Applications**: Ready for OpenAI, Anthropic, and other providers
- **Content Generation**: Template system and content processing
- **CLI Tools**: Rich terminal interface with Click
- **API Services**: Async foundation for web services
- **Data Processing**: Async file operations and batch processing
- **Microservices**: SOLID architecture for maintainable services

## 🔧 Customization

### Adding New Services

1. **Define Interface** in `interfaces/`:
   ```python
   class INewService(Protocol):
       def do_something(self, data: str) -> str: ...
   ```

2. **Implement Service** in `services/`:
   ```python
   class NewService(INewService):
       def do_something(self, data: str) -> str:
           return f"Processed: {data}"
   ```

3. **Register in DI Container**:
   ```python
   container.register(INewService, NewService)
   ```

4. **Add Tests**:
   ```python
   def test_new_service():
       service = NewService()
       result = service.do_something("test")
       assert result == "Processed: test"
   ```

### Environment Configuration

Copy `.env.template` to `.env` and customize:

```bash
# Project Information
PROJECT_NAME="your-project-name"
PROJECT_DESCRIPTION="Your project description"
PROJECT_AUTHOR="Your Name"
PROJECT_EMAIL="your.email@example.com"

# API Keys (set your actual keys)
OPENAI_API_KEY="your-api-key"
ANTHROPIC_API_KEY="your-api-key"

# Development Settings
LOG_LEVEL="INFO"
CONFIG_FILE="./config.yaml"
```

## 📚 Examples

The template includes practical examples:

- **SOLID Architecture Demo**: `examples/solid_architecture_demo.py`
- **Content Generation**: Template-based content creation
- **Configuration Management**: YAML/JSON configuration with validation
- **Async Operations**: File I/O and HTTP client examples
- **Testing Patterns**: Unit, integration, and SOLID principle tests

## 🎨 Template Versions

- **v0.0.0**: Initial template with complete SOLID architecture
- **template**: Clean baseline tag for new projects

## 🤝 Contributing to Template

1. Fork this template repository
2. Create a feature branch: `git checkout -b template/new-feature`
3. Make improvements to the template
4. Test with `poetry run pytest -v`
5. Update `TEMPLATE.md` documentation
6. Create a pull request

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🔗 Related

- **Example Project**: [agent-ghostwriter](https://github.com/danieldekay/agent-ghostwriter) - Built from this template
- **Documentation**: See `TEMPLATE.md` for detailed template usage
- **Setup Script**: Use `./scripts/setup.sh --customize` for guided setup

---

**🎯 Start building scalable Python applications with proven SOLID architecture patterns!**

[Use This Template](https://github.com/danieldekay/agent-ghostwriter-template/generate) • [View Example Project](https://github.com/danieldekay/agent-ghostwriter) • [Report Issues](https://github.com/danieldekay/agent-ghostwriter-template/issues)
