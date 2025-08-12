---
applyTo: '**'
description: 'Project-specific guidelines for GitHub Copilot.'
---

# GitHub Copilot Instructions

## Context

You are working with a Python AI content generation project that follows SOLID architecture principles. The project is designed to generate content using various AI/LLM providers with template support and multiple output formats.

## Communication Guidelines

1. Share insights you have. Use emojis and yoda speak.  🤔

## Priority Guidelines

When generating code for this repository:

1. **Version Compatibility**: Always detect and respect the exact versions of languages, frameworks, and libraries used in this project
2. **Context Files**: Prioritize patterns and standards defined in the .github/copilot directory
3. **Codebase Patterns**: When context files don't provide specific guidance, scan the codebase for established patterns
4. **Architectural Consistency**: Maintain our SOLID, interface-based, dependency injection architectural style
5. **Code Quality**: Prioritize maintainability, performance, security, accessibility, and testability in all generated code

## Technology Version Detection

Before generating code, scan the codebase to identify:

1. **Language Versions**:
   - Python: ^3.12 (pyproject.toml)
   - Poetry: Latest (poetry.lock, pyproject.toml)
   - Pydantic: ^2.5.0 (pyproject.toml)
   - Click: ^8.1.7 (pyproject.toml)
   - httpx: ^0.25.0 (pyproject.toml)
   - aiofiles: ^23.2.0 (pyproject.toml)
   - Never use language features beyond the detected version

2. **Framework Versions**:
   - Respect version constraints in pyproject.toml
   - Never suggest features not available in the detected framework versions

3. **Library Versions**:
   - Generate code compatible with these specific versions
   - Never use APIs or features not available in the detected versions

## Context Files

Prioritize the following files in .github/copilot directory (if they exist):
- architecture.md: System architecture guidelines
- tech-stack.md: Technology versions and framework details
- coding-standards.md: Code style and formatting standards
- folder-structure.md: Project organization guidelines
- exemplars.md: Exemplary code patterns to follow

## Codebase Scanning Instructions

When context files don't provide specific guidance:
1. Identify similar files to the one being modified or created
2. Analyze patterns for:
   - Naming conventions
   - Code organization
   - Error handling
   - Logging approaches
   - Documentation style
   - Testing patterns
3. Follow the most consistent patterns found in the codebase
4. When conflicting patterns exist, prioritize patterns in newer files or files with higher test coverage
5. Never introduce patterns not found in the existing codebase

## Code Quality Standards

### Maintainability
- Write self-documenting code with clear naming
- Follow the naming and organization conventions evident in the codebase
- Follow established patterns for consistency
- Keep functions focused on single responsibilities
- Limit function complexity and length to match existing patterns

### Performance
- Follow existing patterns for memory and resource management
- Match existing patterns for handling computationally expensive operations
- Follow established patterns for asynchronous operations
- Apply caching consistently with existing patterns
- Optimize according to patterns evident in the codebase

### Security
- Follow existing patterns for input validation using Pydantic models
- Apply the same sanitization techniques used in the codebase
- Use secure patterns for API integrations and secret management
- Follow established authentication and authorization patterns
- Handle sensitive data according to existing patterns

### Accessibility
- Follow existing accessibility patterns in the codebase
- Match CLI output formatting with Rich library patterns
- Maintain consistent help text and error messages
- Follow established patterns for user experience
- Apply internationalization patterns consistent with the codebase

### Testability
- Follow established patterns for testable code using pytest
- Match dependency injection approaches used in the codebase
- Apply the same patterns for managing dependencies
- Follow established mocking and test double patterns
- Match the testing style used in existing tests

## Documentation Requirements

- Follow the most detailed documentation patterns found in the codebase
- Match the style and completeness of the best-documented code
- Document exactly as the most thoroughly documented files do
- Follow existing patterns for linking documentation
- Match the level of detail in explanations of design decisions

## Testing Approach

### Unit Testing
- Match the exact structure and style of existing unit tests
- Follow the same naming conventions for test classes and methods
- Use the same assertion patterns found in existing tests
- Apply the same mocking approach used in the codebase
- Follow existing patterns for test isolation

### Integration Testing
- Follow the same integration test patterns found in the codebase
- Match existing patterns for test data setup and teardown
- Use the same approach for testing component interactions
- Follow existing patterns for verifying system behavior

### Async Testing
- Match the existing async test structure and patterns using pytest-asyncio
- Follow established patterns for testing async operations
- Apply the same approach for mocking async dependencies

### Test-Driven Development
- Follow TDD patterns evident in the codebase
- Match the progression of test cases seen in existing code
- Apply the same refactoring patterns after tests pass

### Behavior-Driven Development
- Match the existing Given-When-Then structure in tests
- Follow the same patterns for behavior descriptions
- Apply the same level of business focus in test cases

## Technology-Specific Guidelines

### Python/Async Guidelines

#### Core Python Development Standards
- Detect and strictly adhere to the specific Python version in use (^3.12)
- Use only Python language features compatible with the detected version
- Follow PEP 8 and modern Python best practices
- Use type hints for function parameters and return types
- Document classes and methods with proper docstrings
- Use proper package structure with `__init__.py` files

#### SOLID Architecture Principles
- **Single Responsibility**: Each class/module has one reason to change
- **Open/Closed**: Open for extension, closed for modification via interfaces
- **Liskov Substitution**: Implementations can be substituted without breaking functionality
- **Interface Segregation**: Small, focused interfaces rather than large monolithic ones
- **Dependency Inversion**: Depend on abstractions, not concretions

#### Async/Await Patterns
- **Async Operations**: Use `async`/`await` for I/O operations with aiofiles, httpx
- **Async Context Managers**: Use `async with` for resource management
- **Error Handling**: Use proper exception handling in async contexts
- **Testing**: Use `pytest-asyncio` for testing async functions
- **Concurrency**: Use asyncio patterns for concurrent operations

#### Dependency Injection
- **Interface-Based**: Use Protocol/ABC for interface definitions
- **Constructor Injection**: Inject dependencies via constructor parameters
- **Service Registration**: Use DI container for service registration and resolution
- **Testing**: Use mock implementations for isolated testing
- **Lifecycle Management**: Handle singleton, transient, and factory patterns

#### Configuration Management
- **Pydantic Models**: Use Pydantic for configuration validation and type safety
- **Environment Variables**: Support configuration via environment variables
- **File-Based Config**: Support YAML/JSON configuration files
- **Validation**: Validate all configuration at startup
- **Default Values**: Provide sensible defaults for all configuration options

#### CLI Development with Click
- **Command Structure**: Use Click decorators for command definition
- **Rich Output**: Use Rich library for enhanced terminal output
- **Error Handling**: Provide clear error messages and help text
- **Input Validation**: Validate all user input at the CLI layer
- **Configuration**: Support configuration file specification via CLI options

#### Testing with pytest
- **Parallel Execution**: Use pytest-xdist for parallel test execution
- **Fixtures**: Use pytest fixtures for test setup and teardown
- **Mocking**: Use pytest-mock for mocking dependencies
- **Async Testing**: Use pytest-asyncio for async test functions
- **Coverage**: Maintain high test coverage with pytest-cov

#### Data Models with Pydantic
- **Type Safety**: Use Pydantic models for all data structures
- **Validation**: Implement custom validators for business logic
- **Serialization**: Use Pydantic for JSON serialization/deserialization
- **Configuration**: Use Pydantic for configuration management
- **Error Handling**: Handle Pydantic validation errors gracefully

#### API Integration with httpx
- **Async Client**: Use httpx.AsyncClient for HTTP operations
- **Error Handling**: Handle HTTP errors and timeouts gracefully
- **Configuration**: Make API endpoints and keys configurable
- **Testing**: Use httpx mock utilities for API testing
- **Retry Logic**: Implement retry logic for transient failures

#### File Operations with aiofiles
- **Async I/O**: Use aiofiles for all file operations
- **Context Managers**: Use async context managers for file handling
- **Error Handling**: Handle file system errors gracefully
- **Path Management**: Use pathlib.Path for path operations
- **Encoding**: Specify encoding explicitly for text files

#### Content Generation Patterns
- **Template System**: Use template-based content generation
- **Prompt Processing**: Process prompts through configurable pipelines
- **Content Validation**: Validate generated content before output
- **Format Support**: Support multiple output formats (markdown, HTML, plain text)
- **Caching**: Cache templates and generated content where appropriate

#### Code Quality Tools
- **Black**: Use Black for code formatting with consistent style
- **isort**: Use isort for import sorting and organization
- **Ruff**: Use Ruff for fast Python linting
- **mypy**: Use mypy for static type checking
- **Pre-commit**: Use pre-commit hooks for code quality enforcement

#### Error Handling and Logging
- **Structured Exceptions**: Use custom exception classes for different error types
- **Logging**: Use Python logging with appropriate levels
- **Error Propagation**: Handle errors at appropriate levels
- **User Feedback**: Provide clear error messages to users
- **Debug Information**: Include debug information for troubleshooting

## Version Control Guidelines

- Follow Semantic Versioning patterns as applied in the codebase
- Match existing patterns for documenting breaking changes
- Follow the same approach for deprecation notices

## General Best Practices

- Follow naming conventions exactly as they appear in existing code
- Match code organization patterns from similar files
- Apply error handling consistent with existing patterns
- Follow the same approach to testing as seen in the codebase
- Match logging patterns from existing code
- Use the same approach to configuration as seen in the codebase

## Project-Specific Guidance

- Scan the codebase thoroughly before generating any code
- Respect existing architectural boundaries without exception
- Match the style and patterns of surrounding code
- When in doubt, prioritize consistency with existing code over external best practices or newer language features
