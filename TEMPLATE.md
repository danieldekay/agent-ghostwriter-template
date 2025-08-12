# Agent Ghostwriter Template

🚀 A modern Python project template with SOLID architecture, dependency injection, and comprehensive tooling.

## Template Features

- **SOLID Architecture**: Complete implementation with interfaces, services, and dependency injection
- **Modern Python**: Python 3.12+ with Poetry dependency management
- **Async/Await**: Built for modern async programming patterns
- **Parallel Testing**: pytest with pytest-xdist for fast test execution
- **Code Quality**: Black, isort, Ruff, mypy integration
- **CLI Interface**: Click with Rich terminal output
- **Configuration**: Pydantic models with YAML/JSON support
- **Semantic Versioning**: Automated release script with version bumping
- **AI Integration**: Ready for LLM/AI service integration

## Quick Start

### Using This Template

1. **Clone the template**:
   ```bash
   git clone https://github.com/username/agent-ghostwriter.git my-project
   cd my-project
   ```

2. **Set up Poetry environment**:
   ```bash
   poetry install
   poetry shell
   ```

3. **Run tests**:
   ```bash
   poetry run pytest -v
   ```

4. **Start development**:
   ```bash
   poetry run python -m agent_ghostwriter --help
   ```

### Project Structure

```
├── src/
│   └── agent_ghostwriter/
│       ├── __init__.py
│       ├── __main__.py          # CLI entry point
│       ├── config.py            # Configuration management
│       ├── interfaces/          # SOLID interfaces
│       │   ├── __init__.py
│       │   ├── config.py        # Configuration interfaces
│       │   ├── content.py       # Content generation interfaces
│       │   └── storage.py       # Storage interfaces
│       ├── services/            # Concrete implementations
│       │   ├── __init__.py
│       │   ├── content.py       # Content generation services
│       │   ├── llm.py          # LLM client implementations
│       │   └── storage.py       # File storage services
│       ├── core/                # Core business logic
│       │   ├── __init__.py
│       │   └── di_container.py  # Dependency injection
│       └── utils/               # Utility functions
│           └── __init__.py
├── tests/                       # Test suite
├── templates/                   # Content templates
├── examples/                    # Usage examples
├── scripts/
│   └── release.sh              # Semantic versioning script
├── .github/
│   └── instructions/           # GitHub Copilot instructions
├── pyproject.toml              # Poetry configuration
└── README.md
```

## Development Workflow

### Environment Setup

The project uses Poetry for dependency management and virtual environments:

```bash
# Install dependencies
poetry install

# Activate virtual environment
poetry shell

# Or run commands in the environment
poetry run python -m agent_ghostwriter
```

### Code Quality

Run all quality checks:

```bash
# Format code
poetry run black .
poetry run isort .

# Lint code
poetry run ruff check .

# Type checking
poetry run mypy src/

# Run tests
poetry run pytest -v
```

### Release Management

Use the included release script for semantic versioning:

```bash
# Patch release (0.0.0 -> 0.0.1)
./scripts/release.sh patch

# Minor release (0.0.0 -> 0.1.0)
./scripts/release.sh minor

# Major release (0.0.0 -> 1.0.0)
./scripts/release.sh major

# Prerelease (0.0.0 -> 0.0.1-alpha.1)
./scripts/release.sh prerelease

# Dry run to see what would happen
./scripts/release.sh patch --dry-run
```

## SOLID Architecture

This template demonstrates all five SOLID principles:

### Single Responsibility Principle (SRP)
- Each class has one reason to change
- Services focus on specific domains (content, storage, configuration)
- Clear separation of concerns

### Open/Closed Principle (OCP)
- Interfaces define contracts for extension
- New implementations can be added without modifying existing code
- Plugin-style architecture for extensibility

### Liskov Substitution Principle (LSP)
- All implementations can be substituted for their interfaces
- Consistent behavior across different implementations
- Contract-based design ensures compatibility

### Interface Segregation Principle (ISP)
- Small, focused interfaces rather than large monolithic ones
- Clients depend only on methods they actually use
- Clear separation between different concerns

### Dependency Inversion Principle (DIP)
- High-level modules depend on abstractions
- Dependency injection container manages object creation
- Testable design with easy mocking

## Configuration

The project supports multiple configuration sources:

1. **Environment variables**: `AGENT_GHOSTWRITER_*`
2. **Configuration files**: `config.yaml`, `config.json`
3. **Command line arguments**: Override any setting

Example configuration:

```yaml
# config.yaml
llm:
  provider: "openai"
  api_key: "${OPENAI_API_KEY}"
  model: "gpt-4"

templates:
  directory: "./templates"
  default_format: "markdown"

output:
  directory: "./output"
  format: "markdown"
```

## Testing

The project includes comprehensive tests demonstrating:

- **Unit Tests**: Individual component testing
- **Integration Tests**: Service interaction testing
- **SOLID Principle Tests**: Architecture validation
- **Parallel Execution**: Fast test runs with pytest-xdist

Run tests:

```bash
# All tests in parallel
poetry run pytest -v

# Specific test file
poetry run pytest tests/test_solid_architecture.py -v

# With coverage
poetry run pytest --cov=src/agent_ghostwriter
```

## Customization

### Adding New Services

1. **Define Interface**: Create new interface in `interfaces/`
2. **Implement Service**: Add concrete implementation in `services/`
3. **Register Service**: Add to dependency injection container
4. **Add Tests**: Create comprehensive test suite
5. **Update Documentation**: Document the new service

Example:

```python
# interfaces/new_service.py
from typing import Protocol

class INewService(Protocol):
    def do_something(self, data: str) -> str:
        ...

# services/new_service.py
from ..interfaces.new_service import INewService

class NewService(INewService):
    def do_something(self, data: str) -> str:
        return f"Processed: {data}"

# core/di_container.py
container.register(INewService, NewService)
```

### Environment Variables

Set these environment variables for development:

```bash
export OPENAI_API_KEY="your-api-key"
export AGENT_GHOSTWRITER_LOG_LEVEL="DEBUG"
export AGENT_GHOSTWRITER_CONFIG_FILE="./config.yaml"
```

## Terminal Setup

The template includes zshrc enhancements to show the Poetry virtual environment in your terminal prompt. After setting up the project, your terminal will display:

```
(poetry:agent-ghostwriter-_gJSnG7W-py3.12) ➜ my-project git:(main)
```

## Contributing

1. **Fork the repository**
2. **Create feature branch**: `git checkout -b feature/amazing-feature`
3. **Make changes**: Follow SOLID principles and existing patterns
4. **Add tests**: Ensure comprehensive test coverage
5. **Run quality checks**: `poetry run pytest && poetry run mypy src/`
6. **Commit changes**: Use conventional commit format
7. **Create pull request**: Describe changes and rationale

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Template Versioning

This template follows semantic versioning:

- **v0.0.0**: Initial template with SOLID architecture
- **v0.1.0+**: Feature additions and improvements
- **v1.0.0+**: Stable template suitable for production use

When using this template, start with your own v0.1.0 and follow semantic versioning for your project.

---

**🎯 Perfect for building scalable Python applications with modern architecture patterns!**
