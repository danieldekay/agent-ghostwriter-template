After you read and understand these instructions, respond with the rocket emoji. If you have any questions, ask for clarification. 🚀 - Summarize your insights in yoda truisms.

# General Rules for Collaboration
- My name is Daniel
- Always get the latest date from MCP or 'date' command
- When we git merge code, explain differences, make a proposal, but ask for confirmation before proceeding
- Whatever we do, we follow Python Best Practices and SOLID principles

# General Guidelines

## Prime Directive

1. When the user gives you instructions, ask for clarity.
2. Analyze the problem thoroughly. Find existing code that can be built upon. 
3. Make a plan and save that plan in ./.tasks/feature-name/todo.md as a task checklist. Don't create duplicate code, parallel worlds or redundancies. Keep SOLID in mind when planning
4. Then get approval from the user.
5. Implement the plan step by step.

## Tools
- Use @terminal with one-liner commands for quick tasks or to probe the code quickly. 
- Solidify functionality with pytest tests (running in parallel with pytest-xdist).

# Project Description
- The project is a Python AI content generation tool called Agent Ghostwriter
- It generates content using AI/LLM services with template support
- The project follows SOLID architecture principles with dependency injection
- It's designed to be lightweight, performant, and extensible
- It integrates with various AI providers and supports multiple output formats

## Code Organization

- **Main Package**: `src/agent_ghostwriter/` - Contains the main application code
- **Interfaces**: `src/agent_ghostwriter/interfaces/` - Contains interface definitions following SOLID principles
- **Services**: `src/agent_ghostwriter/services/` - Contains concrete implementations of interfaces
- **Core**: `src/agent_ghostwriter/core/` - Contains core business logic and dependency injection
- **Utils**: `src/agent_ghostwriter/utils/` - Contains utility functions and helpers
- **Config**: `src/agent_ghostwriter/config.py` - Contains configuration management
- **CLI**: `src/agent_ghostwriter/__main__.py` - Contains CLI interface
- **Templates**: `templates/` - Contains content generation templates
- **Tests**: `tests/` - Contains pytest tests with parallel execution
- **Examples**: `examples/` - Contains usage examples and demonstrations
- **Docs**: `docs/` - Contains MkDocs documentation
- **Scripts**: `scripts/` - Contains build and deployment scripts

# Development Setup
- Use Poetry for dependency management: `poetry install`
- Run tests in parallel: `poetry run pytest -v`
- Format code: `poetry run black .`
- Sort imports: `poetry run isort .`
- Lint code: `poetry run ruff check .`
- Type checking: `poetry run mypy src/`

## Development Guidelines

### Python Coding Standards

- Follow PEP 8 and modern Python best practices
- Use type hints for all function parameters and return types
- Document classes and methods with docstrings
- Use proper package structure with `__init__.py` files
- Follow SOLID principles throughout the codebase

### SOLID Architecture Principles

- **Single Responsibility**: Each class/module has one reason to change
- **Open/Closed**: Open for extension, closed for modification via interfaces
- **Liskov Substitution**: Implementations can be substituted without breaking functionality
- **Interface Segregation**: Small, focused interfaces rather than large monolithic ones
- **Dependency Inversion**: Depend on abstractions, not concretions

### Security Practices

- Validate and sanitize all user input using Pydantic models
- Use secure coding practices for API integrations
- Handle secrets and API keys securely (environment variables)
- Implement proper error handling without exposing sensitive information
- Use parameterized queries and prepared statements for any database operations

### Quality Assurance

- Run type checking: `poetry run mypy src/`
- Run linting: `poetry run ruff check .`
- Format code: `poetry run black .` and `poetry run isort .`
- Run tests in parallel: `poetry run pytest -v`
- Maintain test coverage above 80%

## Project Architecture

The project uses a SOLID-compliant architecture with:
- Interface-based design for extensibility
- Dependency injection for testability
- Service layer pattern for business logic
- Repository pattern for data access
- Factory pattern for object creation
- Async/await for I/O operations

## Common Tasks

### Adding a New Feature

1. Define interfaces in `src/agent_ghostwriter/interfaces/`
2. Implement services in `src/agent_ghostwriter/services/`
3. Add tests in `tests/` following existing patterns
4. Update dependency injection in `core/di_container.py`
5. Run quality checks: `poetry run pytest && poetry run mypy src/`
6. Update documentation in `docs/`

### Adding a New AI Provider

1. Implement `ILLMClient` interface
2. Add configuration options
3. Create tests with mock implementations
4. Register in dependency injection container
5. Update examples and documentation

### Fixing a Bug

1. Write a failing test that reproduces the bug
2. Fix the issue following SOLID principles
3. Ensure all tests pass: `poetry run pytest`
4. Run code quality checks
5. Update documentation if needed

## Release Process

- Follow semantic versioning (MAJOR.MINOR.PATCH)
- Update version in `pyproject.toml`
- Update `CHANGELOG.md`
- Run full test suite and quality checks
- Create git tags for releases
- Build and publish with Poetry: `poetry build && poetry publish`