# Quisentrax Development Guide

This document describes how to set up, run, test, and contribute to the Quisentrax codebase.

## 1. Prerequisites

Install:

- [uv](https://docs.astral.sh/uv/getting-started/installation/) (manages the project Python interpreter and environment)
- Git
- Docker Desktop or Docker Engine (required for database development)

The project pins Python **3.15.3** in `.python-version` for local development. You do not need to install Python separately; `uv` can install the pinned interpreter. The package continues to support Python 3.11 and later.

## 2. Clone and Install

```bash
git clone https://github.com/dakporhonor/openresearch.git
cd openresearch

# Install the exact Python version pinned in .python-version
uv python install

# Create/sync the project environment from the committed lockfile
uv sync --locked

# Confirm the interpreter selected for this project
uv run python --version
```

The repository URL and directory name will be updated following the repository rename.

### Updating the Python development pin

When intentionally changing the project's development Python version, run:

```bash
uv python pin 3.15.3
uv python install
uv sync
```

Commit the resulting `.python-version` change and any intentional `uv.lock` changes. Do not change `requires-python` in `pyproject.toml` as part of a development pin update unless the project's minimum supported Python version is being changed deliberately and separately.

## 3. Environment Configuration

Create a local environment file:

```bash
cp .env.example .env
```

Never commit `.env` or real credentials.

Application configuration is managed through Pydantic Settings.

Environment variables should use uppercase names corresponding to Settings fields.

## 4. Run the Application

Start PostgreSQL in the background and wait for it to become healthy:

```bash
docker compose up -d quisentrax_db
docker compose ps
```

The connection URL is configured with `DATABASE_URL` in `.env`. The example values are for local development only; use a different password for any shared or deployed environment.

The Database migration is run using alembic. Some useful commands are:

- Generate migration from model metadata

```bash
uv run alembic revision --autogenerate -m "create research project tables"
```

- Apply migrations

```bash
uv run alembic upgrade head
```

- Check current database migration version

```bash
uv run alembic current
```

- View migration history

```bash
uv run alembic history
```

- Roll back one migration

```bash
uv run alembic downgrade -1
```

Start the development server:

```bash
uv run fastapi dev
```

Endpoints:

- API: <http://127.0.0.1:8000>
- Swagger: <http://127.0.0.1:8000/docs>
- Health: <http://127.0.0.1:8000/health>

Stop PostgreSQL and keep its data:

```bash
docker compose down
```

To remove the database volume and all local database data, run `docker compose down -v`.

## 5. Project Structure

The project uses a `src/` layout.

```text
src/quisentrax/
├── api/
│   ├── v1/
│   └── dependencies.py
├── core/
│   ├── config.py
│   └── database.py
├── models/
├── schemas/
├── services/
├── repositories/
└── main.py

tests/
├── conftest.py
├── unit/
└── integration/
```

### Module responsibilities

| Module | Responsibility |
| --- | --- |
| api | HTTP endpoints and routing |
| core | Configuration and shared infrastructure |
| models | Database entities |
| schemas | Request and response validation |
| services | Business logic |
| repositories | Data access |
| tests | Automated testing |

Introduce modules incrementally as functionality is implemented.

## 6. Testing

We use Pytest.

Run all tests:

```bash
uv run pytest
```

Run specific test categories:

```bash
uv run pytest tests/unit
uv run pytest tests/integration
```

Verbose output:

```bash
uv run pytest -v
```

### Testing conventions

- Every new feature should include relevant tests.
- Unit tests should isolate individual components.
- Integration tests should verify interactions between components.
- Shared fixtures belong in `conftest.py`.
- Fixtures should use function scope by default unless broader scope is justified.
- Tests should not depend on execution order.
- External services should be mocked or replaced with controlled test infrastructure where appropriate.

## 7. Code Quality

We use Ruff for linting, formatting, and import sorting.

Check lint:

```bash
uv run ruff check .
```

Apply automatic fixes:

```bash
uv run ruff check --fix .
```

Check formatting:

```bash
uv run ruff format --check .
```

Apply formatting:

```bash
uv run ruff format .
```

Run all checks before submitting a PR.

## 8. Git Workflow

We follow a branch-based development workflow.

Never commit directly to `main`.

### Branch naming

- `feature/OR-001-project-setup`
- `fix/OR-005-ingestion-error`
- `docs/update-readme`
- `chore/update-dependencies`

### Typical workflow

```bash
git switch main
git pull origin main

git switch -c feature/OR-001-project-setup

# Implement changes

uv run pytest
uv run ruff check .
uv run ruff format --check .

git add .
git commit -m "feat: initialize project foundation"

git push -u origin feature/OR-001-project-setup
```

Open a pull request against `main`.

### Pull request conventions

- Reference the related GitHub issue.
- Use closing keywords such as `Closes #123` when the PR should close an issue after merging.
- Explain what changed and why.
- Include tests and documentation where appropriate.
- Keep PRs focused.
- Resolve review feedback before merging.

## 9. Architecture Guidelines

- Prefer a modular monolith initially.
- Keep business logic out of API route handlers.
- Use Pydantic schemas for API validation.
- Use services to coordinate business operations.
- Use repositories to isolate persistence concerns where appropriate.
- Keep database models separate from API request and response schemas.
- Use dependency injection for shared resources.
- Keep deterministic data processing independent of LLM orchestration.
- Make external integrations replaceable and testable.

Architecture decisions with significant long-term consequences should be documented as Architecture Decision Records (ADRs).

## 10. Definition of Done

A task is complete when:

- Implementation satisfies the issue's acceptance criteria.
- Appropriate tests are added and passing.
- Ruff lint and format checks pass.
- Error handling is explicit.
- Security implications are considered.
- Documentation is updated where necessary.
- No secrets or local environment files are committed.
- Changes are reviewed and merged through a PR.
