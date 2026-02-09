# Project Commands Guide (v1.0)

This guide covers the essential commands for managing, building, and running the FastAPI application using `uv`.

## 1. Environment Setup

Initialize the project and install dependencies defined in `pyproject.toml`.

```bash
uv sync
# Creates a virtual environment (.venv) and installs dependencies.
```

## 2. Managing Dependencies

### Adding a Package
To add a new library (e.g., `requests`):

```bash
uv add requests
# Updates pyproject.toml and uv.lock, then installs the package.
```

### Adding a Development Package
To add a tool only needed for development or testing (e.g., `pytest`, `ruff`):

```bash
uv add --dev pytest
```

### Removing a Package

```bash
uv remove requests
```

### Updating Lockfile
To refresh the `uv.lock` file ensuring consistent versions:

```bash
uv lock
```

### Managing Dependency Groups
Groups (like `dev`) allow you to separate test/doc tools from production code.

- **Add to a group**: `uv add --group dev pytest`
- **Install only production deps**: `uv sync --no-dev`
- **Install specific group**: `uv sync --group dev`

### Listing Installed Packages

To see what is installed in your current environment:

```bash
uv pip list
# Shows a simple list of packages and versions
```

To see a dependency tree (who depends on what):

```bash
uv tree
# Shows a hierarchical view of dependencies
```

## 3. Running the Application

### Development Mode
Starts the server with auto-reload enabled. Best for local development.

```bash
uv run fastapi dev app/main.py
# Default URL: http://127.0.0.1:8000
```

### Production Mode
Starts the server optimized for production (no auto-reload).

```bash
uv run fastapi run app/main.py
# Default URL: http://127.0.0.1:8000
```

## 4. Testing

Run the test suite using `pytest`.

```bash
uv run pytest
# Runs all tests in the tests/ directory.
```

## 5. Cleaning Up

To remove the virtual environment and cached files (command line utility, not `uv` specific, but useful context):

```bash
rm -rf .venv .pytest_cache
```
