# Agent Ghostwriter

🤖 **AI-powered content generation tool with SOLID architecture**

A modern Python application built for AI-driven content creation workflows, featuring a complete SOLID architecture with dependency injection, async operations, and comprehensive tooling.

## 🚀 Features

- **SOLID Architecture**: Complete implementation with interfaces, services, and dependency injection
- **AI Integration**: Ready for multiple LLM providers (OpenAI, Anthropic, etc.)
- **Async Operations**: Built with modern async/await patterns using httpx and aiofiles
- **Parallel Testing**: Fast test execution with pytest-xdist
- **Modern Tooling**: Black, isort, Ruff, mypy integration
- **CLI Interface**: Rich terminal output with Click
- **Template System**: Flexible content generation with template support
- **Configuration**: Pydantic models with YAML/JSON support

## 📦 Installation

This project uses [Poetry](https://python-poetry.org/) for dependency management.

### Prerequisites
- Python 3.12+
- Poetry for dependency management

### Setup

```bash
# Clone the repository (if you haven't already)
git clone https://github.com/danieldekay/agent-ghostwriter.git
cd agent-ghostwriter

# Install dependencies
poetry install

# For development with all optional dependencies
poetry install --with dev,test,docs

# Activate virtual environment
poetry shell

# Run tests to verify setup
poetry run pytest -v
```

## 🔧 Configuration

Create a `config.yaml` file or set environment variables:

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

### Environment Variables
```bash
export OPENAI_API_KEY="your-api-key"
export AGENT_GHOSTWRITER_LOG_LEVEL="INFO"
export AGENT_GHOSTWRITER_CONFIG_FILE="./config.yaml"
```

## 🏃‍♂️ Usage

### Command Line Interface

```bash
poetry run python -m agent_ghostwriter
```

### Running tests

```bash
poetry run pytest
```

### Code formatting and linting

```bash
# Format code
poetry run black .
poetry run isort .

# Lint code
poetry run ruff check .
poetry run mypy .
```

### Building documentation

```bash
poetry run mkdocs serve
```

## Project Structure

```
agent-ghostwriter/
├── src/
│   └── agent_ghostwriter/          # Main package
│       ├── __init__.py
│       ├── __main__.py             # CLI entry point
│       ├── core/                   # Core business logic
│       ├── utils/                  # Utility functions
│       └── config/                 # Configuration handling
├── tests/                          # Test suite
├── docs/                           # Documentation
├── scripts/                        # Development scripts
├── pyproject.toml                  # Project configuration
└── README.md                       # This file
```

## License

MIT License
