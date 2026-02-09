# Python Build Systems Reference (v1.0)

This guide compares the most common Python build backends (the tools that build your code into a package) to help you understand alternatives to `hatchling`.

## 1. Hatchling (Our Choice)
**Used by:** Hatch, uv (default often recommended)
**Pros:**
-   Modern, standards-based (PEP 621).
-   Fast and extensible.
-   Direct support for included/excluded files.
-   Great integration with modern tools like `uv`.

**Config (`pyproject.toml`):**
```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

## 2. Setuptools
**Used by:** `pip` (historically), existing legacy projects.
**Pros:**
-   The de-facto standard for over a decade.
-   Massive ecosystem compatibility.
**Cons:**
-   Configuration can be complex (`setup.py` vs `setup.cfg` vs `pyproject.toml`).
-   Slower and heavier than modern alternatives.

**Config:**
```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"
```

## 3. Poetry Core
**Used by:** Poetry.
**Pros:**
-   Very popular, user-friendly.
-   Strict dependency resolution (though `uv` handles this now).
**Cons:**
-   Often tied tightly to the `poetry` CLI tool (though `poetry-core` is standalone).
-   Non-standard lockfile format (poetry.lock) compared to standards `uv` aims for.

**Config:**
```toml
[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

## 4. Flit Core
**Used by:** Flit.
**Pros:**
-   Extremely lightweight.
-   Perfect for simple, pure-Python packages.
-   Zero configuration (infers metadata from docstrings).
**Cons:**
-   Less flexible for complex builds (e.g., C extensions, complex file inclusion).

**Config:**
```toml
[build-system]
requires = ["flit_core>=3.2"]
build-backend = "flit_core.buildapi"
```

## Summary / Recommendation
For a new project using `uv`, **Hatchling** or **Flit** are the best "modern" choices. We chose **Hatchling** for this demo because it offers a good balance of modern features and flexibility without the overhead of Setuptools.
