# Agent Ghostwriter

A modern Python project following 2025 best practices with Poetry dependency management.

## Installation

This project uses [Poetry](https://python-poetry.org/) for dependency management. Install Poetry first if you haven't already:

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

Then install the project dependencies:

```bash
poetry install
```

For development with all optional dependencies:

```bash
poetry install --with dev,test,docs
```

## Development

### Running the application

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
