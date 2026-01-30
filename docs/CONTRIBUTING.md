# Contributing to MCPEasy

Thank you for your interest in contributing to MCPEasy! 🎉

## Development Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/jadenitishraj/mcpeasy.git
   cd mcpeasy
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install in development mode:**
   ```bash
   pip install -e ".[dev]"
   ```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=mcpeasy

# Run specific test
pytest tests/test_client.py::TestMCPClient::test_list_tools
```

## Code Style

We use:
- **Black** for code formatting
- **Ruff** for linting
- **MyPy** for type checking

```bash
# Format code
black mcpeasy/

# Check formatting
black --check mcpeasy/

# Run linter
ruff check mcpeasy/

# Type check
mypy mcpeasy/
```

## Making Changes

1. Create a new branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes

3. Add tests for new functionality

4. Ensure tests pass:
   ```bash
   pytest
   ```

5. Format and lint:
   ```bash
   black mcpeasy/
   ruff check mcpeasy/
   ```

6. Commit your changes:
   ```bash
   git commit -m "Add feature: your feature description"
   ```

7. Push and create a PR:
   ```bash
   git push origin feature/your-feature-name
   ```

## Pull Request Guidelines

- Write clear, descriptive commit messages
- Add tests for new features
- Update documentation as needed
- Ensure all tests pass
- Keep PRs focused on a single feature/fix

## Reporting Issues

- Use the GitHub issue tracker
- Include Python version and OS
- Provide minimal reproducible example
- Describe expected vs actual behavior

## Questions?

Feel free to open an issue for questions or discussions!

Thank you for contributing! 🙏
