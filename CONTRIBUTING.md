# Contributing to Shiplog

Thank you for your interest in contributing to Shiplog! This guide will help you get started.

## Getting Started

1. **Fork** the repository on GitHub
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/<your-username>/shiplog.git
   cd shiplog
   ```
3. **Install dependencies**:
   ```bash
   poetry install
   ```
4. **Create a branch** for your work:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Workflow

### Running Tests

```bash
poetry run pytest
```

### Linting & Formatting

```bash
# Check formatting
poetry run black --check .

# Auto-format
poetry run black .

# Lint
poetry run ruff check .

# Type check
poetry run mypy .
```

### Pre-commit Hooks

We use pre-commit hooks to enforce code quality. Install them with:

```bash
poetry run pre-commit install
```

## Code Standards

- **Python 3.11+** - use modern syntax and type hints
- **Type annotations** - all functions must have full type annotations
- **Docstrings** - use Google-style docstrings for public functions
- **Line length** - 88 characters (Black default)
- **Imports** - sorted with `ruff` (isort-compatible)

## Pull Request Guidelines

1. **One feature/fix per PR** - keep changes focused
2. **Write tests** - all new functionality must include tests
3. **Update docs** - update relevant documentation
4. **Conventional commits** - use [Conventional Commits](https://www.conventionalcommits.org/):
   - `feat:` new feature
   - `fix:` bug fix
   - `docs:` documentation
   - `test:` tests
   - `refactor:` code refactoring
   - `chore:` maintenance
5. **Pass CI** - all checks must pass before merge

## PR Checklist

- [ ] Tests pass (`poetry run pytest`)
- [ ] Linting passes (`poetry run ruff check .`)
- [ ] Formatting passes (`poetry run black --check .`)
- [ ] Types pass (`poetry run mypy .`)
- [ ] Documentation updated (if applicable)
- [ ] Changelog entry added (if applicable)

## Issue Labels

- `good first issue` - great for newcomers
- `help wanted` - we'd love your help
- `bug` - something isn't working
- `enhancement` - new feature or improvement
- `documentation` - docs improvements

## Reporting Bugs

Please use the **Bug Report** issue template and include:

1. Steps to reproduce
2. Expected behavior
3. Actual behavior
4. Environment (OS, Python version, Shiplog version)

## Requesting Features

Please use the **Feature Request** issue template and include:

1. Problem description
2. Proposed solution
3. Alternatives considered

## Questions?

Open a [GitHub Discussion](https://github.com/shiplog/shiplog/discussions) for general questions or ideas.

---

Thank you for helping make Shiplog better!
