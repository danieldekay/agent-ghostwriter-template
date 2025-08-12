# Agent Ghostwriter

Welcome to Agent Ghostwriter, a modern Python toolkit for AI-powered content generation.

## Features

- 🚀 **Modern Python**: Built with Python 3.12+ and modern best practices
- 📝 **Template System**: Flexible template-based content generation
- 🔧 **CLI Interface**: Easy-to-use command-line interface
- 📚 **Rich Configuration**: YAML-based configuration with validation
- 🧪 **Well Tested**: Comprehensive test suite with high coverage
- 📖 **Fully Documented**: Complete documentation with examples

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/username/agent-ghostwriter.git
cd agent-ghostwriter

# Install with Poetry
poetry install

# Or install from PyPI (when published)
pip install agent-ghostwriter
```

### Basic Usage

```bash
# Generate content from a prompt
poetry run agent-ghostwriter generate "Write about Python best practices"

# Use a template
poetry run agent-ghostwriter generate "Write a blog post" --template blog-post

# Save to file
poetry run agent-ghostwriter generate "Write documentation" --output docs/guide.md
```

### Python API

```python
from agent_ghostwriter import ContentGenerator, Config

# Create configuration
config = Config(
    max_tokens=1000,
    temperature=0.7
)

# Initialize generator
generator = ContentGenerator(config)

# Generate content
content = generator.generate("Write about AI and automation")
print(content)
```

## Project Structure

This project follows modern Python packaging standards:

- **src layout**: Code is organized in `src/agent_ghostwriter/`
- **Poetry**: Dependency management and packaging
- **Type hints**: Full type annotation support
- **Testing**: pytest with comprehensive test coverage
- **Linting**: Black, isort, ruff, and mypy for code quality
- **Documentation**: MkDocs with Material theme

## Contributing

We welcome contributions! Please see our [Contributing Guide](contributing.md) for details.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
