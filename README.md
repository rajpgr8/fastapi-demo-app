# FastAPI Best Practices Demo

This is a demo application showcasing best practices for building FastAPI applications using `uv` for dependency management.

## Features

- **Project Structure**: Scalable and organized directory structure.
- **Dependency Management**: Uses `uv` for fast and reliable package management.
- **API Versioning**: API routes are versioned (e.g., `/api/v1`).
- **Pydantic Models**: Data validation using Pydantic schemas.
- **Testing**: Includes unit tests using `pytest`.

## Setup

1.  **Install `uv`**: Ensure you have `uv` installed.
2.  **Install Dependencies**:
    ```bash
    uv sync
    ```

## Running the Application

Start the development server:

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.
Check the interactive documentation at `http://127.0.0.1:8000/docs`.

## Running Tests

Run the test suite:

```bash
uv run pytest
```

## Manual Testing

You can manually test the API using the interactive documentation or command-line tools.

### 1. Interactive Docs (Swagger UI)

1.  Start the server: `uv run uvicorn app.main:app --reload`
2.  Open **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)** in your browser.
3.  Click on an endpoint (e.g., `POST /api/v1/`), click **Try it out**, fill in the details, and click **Execute**.

### 2. Command Line (curl)

**Create an Item:**
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/api/v1/' \
  -H 'Content-Type: application/json' \
  -d '{
  "title": "Test Item",
  "description": "Created via curl"
}'
```

**Get All Items:**
```bash
curl 'http://127.0.0.1:8000/api/v1/'
```

## Code Quality & Testing

This project uses several tools to ensure code quality and correctness.

### 1. Linting
We use **ruff** for linting. It catches syntax errors, style issues, and potential bugs.
```bash
uv run ruff check .
```

### 2. Formatting
We use **ruff** for code formatting. It ensures a consistent code style across the project.
```bash
uv run ruff format .
```

### 3. Type Checking
We use **mypy** for static type checking. It helps catch type-related errors before runtime.
```bash
uv run mypy .
```

### 4. Testing
We use **pytest** for running the test suite. To check coverage, use:
```bash
uv run pytest --cov=app
```

### 5. Pre-commit Hooks
We use **pre-commit** to automatically run checks before you commit.
```bash
# Install hooks
uv run pre-commit install

# Run manually
uv run pre-commit run --all-files
```

### 6. Security Analysis
We use **bandit** to check for security issues in the code and **pip-audit** to check for vulnerabilities in dependencies.
```bash
# Check code
uv run bandit -r app/

# Check dependencies
uv run pip-audit
```

### 7. Container Scanning
We recommend scanning your built Docker image for OS-level vulnerabilities.

**Using Trivy:**
```bash
# Install Trivy first (https://aquasecurity.github.io/trivy/)
trivy image fastapi-demo
```

**Using Docker Scout:**
```bash
docker scout quickview fastapi-demo
docker scout cves fastapi-demo
```


## Cheatsheet

| Task | Command |
| :--- | :--- |
| **Run Tests** | `uv run pytest` |
| **Test Coverage** | `uv run pytest --cov=app` |
| **Lint Code** | `uv run ruff check .` |
| **Format Code** | `uv run ruff format .` |
| **Type Check** | `uv run mypy .` |
| **Security (Code)** | `uv run bandit -r app/` |
| **Security (Deps)** | `uv run pip-audit` |
| **Pre-commit Scan** | `uv run pre-commit run --all-files` |
| **Pre-commit Install** | `uv run pre-commit install` |
| **Run App** | `uv run uvicorn app.main:app --reload` |
| **Docker Build** | `docker build -t fastapi-demo .` |
| **Docker Run** | `docker run -p 8000:8000 fastapi-demo` |
| **Scan Image (Trivy)** | `trivy image fastapi-demo` |
| **Scan Image (Scout)** | `docker scout quickview fastapi-demo` |


## Docker Strategy
We use a **Multi-Stage Build** to keep images small (~150MB). The final image runs as a non-root **standard user** (`app`) for security and uses `python:3.12-slim` to minimize attack surface.





