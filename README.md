# 🧱 Pyforge

<img src="https://i.imgur.com/XU9FqCR.png" style="display: block; margin: 16px auto;" alt="Pyforge" width="400">

**Pyforge** is a **modern FastAPI backend starter template** designed for **production-grade Python 3.14+** development.
It's built with **clean architecture**, **async-first design**, and **developer experience** in mind — featuring **uv**, **Ruff**, **SQLAlchemy 2.0**, **Pydantic v2**, and **structured logging** out of the box.

<div align="center">

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![uv](https://img.shields.io/badge/uv-000000?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Uvicorn](https://img.shields.io/badge/uvicorn-05998b?style=for-the-badge&logo=uvicorn&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-DC382D?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![Alembic](https://img.shields.io/badge/Alembic-000000?style=for-the-badge)
![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?style=for-the-badge)
![Ruff](https://img.shields.io/badge/Ruff-000000?style=for-the-badge&logo=ruff&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![httpx](https://img.shields.io/badge/httpx-000000?style=for-the-badge)
![structlog](https://img.shields.io/badge/structlog-000000?style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white)

</div>

---

## 🚀 Key Features

✅ **Modern Stack**

* Python **3.14** + `uv` for reproducible, lightning-fast dependency management
* Async-first **FastAPI** + **Uvicorn** for high performance
* **SQLAlchemy 2.0 async ORM** with **Alembic** migrations
* **Pydantic v2** and `pydantic-settings` for configuration
* **Ruff** for linting, formatting, and static type checks
* **pytest** + **httpx** for async testing
* **structlog** for production-ready structured logging
* **Docker** for containerization
* **GitHub Actions CI** for automatic quality checks

✅ **Clean Architecture**

```
src/app/
├── api/          # Routes + dependency wiring
├── core/         # Config, logging, security, rate limiting
├── db/           # DB engine, sessions, migrations
├── models/       # ORM entities
├── schemas/      # Pydantic models
├── services/     # Business logic
├── exceptions/   # Custom errors & handlers
└── tests/        # Unit and integration tests
```

---

## 🧰 Getting Started

### 1. Install `uv`

`uv` replaces `pip`, `virtualenv`, and `poetry` with one fast tool.
Follow official installation:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Clone and bootstrap the template

```bash
git clone https://github.com/helioLJ/pyforge.git
cd pyforge
uv sync
```

> 💡 **Recommendation:** Always pin Python to **3.14+** in your `.tool-versions` or `pyproject.toml` for consistency.

### 3. Run the app

```bash
# Option 1: Using FastAPI CLI (simpler)
uv run fastapi run src/app/main.py --reload

# Option 2: Using uvicorn directly (more control)
PYTHONPATH=src uv run uvicorn app.main:app --reload
```

Your API will be live at:
👉 [http://localhost:8000/docs](http://localhost:8000/docs)

---

## ⚙️ Configuration

All configuration is handled through **`pydantic-settings`**.

### Default `.env.example`

```env
DATABASE_URL=sqlite+aiosqlite:///./pyforge.db
DEBUG=False
APP_NAME=Pyforge
```

### Guidelines

* Never hardcode secrets in code; always use `.env` or secret managers.
* Use `model_config = SettingsConfigDict(env_file=".env")` to load automatically.
* For multiple environments, use `.env.development`, `.env.staging`, `.env.production`.

---

## 🪵 Logging

Pyforge uses **structlog** for **JSON-formatted structured logging**, ideal for observability platforms like Grafana or Datadog.

### Recommendations

* Use contextual loggers (`structlog.get_logger().bind(request_id=...)`).
* Keep logs structured, not human-formatted.
* Use `INFO` in production and `DEBUG` in development.
* Avoid `print()` entirely — always log.

Example:

```python
import structlog
log = structlog.get_logger()

log.info("user.created", user_id=123, email="john@example.com")
```

---

## 🧠 Architecture Guidelines

### Clean Architecture Layers

| Layer              | Purpose                   | Example Folder       |
| ------------------ | ------------------------- | -------------------- |
| **Domain**         | Entities / Models         | `app/models`         |
| **Application**    | Business logic            | `app/services`        |
| **Infrastructure** | Database, logging, config | `app/core`, `app/db`  |
| **Interface**      | API endpoints             | `app/api`             |

✅ Keep dependencies **inward only** — outer layers depend on inner ones.
✅ Avoid circular imports by organizing feature modules clearly.
✅ Each domain (e.g. `users`, `todos`) should have its own schema, service, and router file.

---

## 🧪 Testing

### Run tests

```bash
uv run pytest -v
```

### Recommendations

* Use `pytest-asyncio` for async endpoints.
* Group tests under `src/app/tests/`.
* Prefer `httpx.AsyncClient` with `ASGITransport` for integration tests:

  ```python
  from httpx import AsyncClient, ASGITransport
  from app.main import app
  
  @pytest.mark.asyncio
  async def test_health():
      async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
          res = await ac.get("/health")
      assert res.status_code == 200
  ```
* Always test **both** happy-path and error scenarios.
* Use fixtures for database sessions and mock data.

---

## 🧹 Code Quality

### Ruff (Linter + Formatter + Type Checker)

Run checks and formatting:

```bash
uv run ruff check .
uv run ruff format .
```

#### Guidelines

* Stick to 100-char lines (`line-length = 100`).
* Let Ruff handle formatting automatically.
* Run Ruff before committing (`pre-commit` configured).
* Use type annotations everywhere; Ruff's type rules (`--select TYP`) ensure type safety.

---

## 🔄 Pre-Commit Hooks

Set up once:

```bash
pre-commit install
```

Hooks included:

* Ruff linting & formatting
* Pyupgrade (ensures Python 3.14 syntax)

Run manually:

```bash
pre-commit run --all-files
```

---

## 🧱 Database and Migrations

### Initialize Alembic

```bash
uv run alembic init src/app/db/migrations
```

### Create a migration

```bash
uv run alembic revision --autogenerate -m "create users table"
```

### Apply migrations

```bash
uv run alembic upgrade head
```

#### Recommendations

* Always commit migrations with code changes.
* Avoid editing Alembic scripts manually unless absolutely necessary.
* Use descriptive revision messages.

---

## 🧪 CI/CD

Pyforge ships with **GitHub Actions** configured for:

* ✅ Linting (`ruff check`)
* ✅ Type checks (`ruff check --select TYP`)
* ✅ Testing (`pytest`)
* ✅ Packaging (`uv build`)

### Example: `.github/workflows/ci.yml`

```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: astral-sh/setup-uv@v3
      - run: uv sync
      - run: uv run ruff check .
      - run: uv run pytest -q
```

#### Recommendations

* Keep CI fast: don't rebuild Docker here unless required.
* Extend with deploy stage only in private/prod repos.
* Store secrets in GitHub Encrypted Secrets, never in `.env`.

---

## 🐳 Docker Setup

### Build and run locally

```bash
docker compose up --build
```

### Guidelines

* Use **multi-stage builds** for smaller images.
* Base image: `python:3.14-slim`.
* Always set `PYTHONUNBUFFERED=1` for real-time logs.
* Use `uv` inside Docker for consistent deps.
* Expose port `8000` (FastAPI default).

---

## 🧭 Development Workflow

1. **Create your feature branch**

   ```bash
   git checkout -b feat/add-auth
   ```
2. **Run app**

   ```bash
   uv run fastapi run src/app/main.py --reload
   ```
3. **Test before commit**

   ```bash
   uv run pytest
   pre-commit run --all-files
   ```
4. **Push and PR**
   GitHub Actions will validate code automatically.

---

## 🧩 Extending Pyforge

Pyforge is intentionally **modular**. You can easily extend or replace components:

| Component  | Default           | Alternative Options    |
| ---------- | ----------------- | ---------------------- |
| CI/CD      | GitHub Actions    | GitLab CI, CircleCI    |
| ORM        | SQLAlchemy        | Tortoise ORM, GINO     |
| Logger     | structlog         | Loguru (simpler dev)   |
| Auth       | JWT via FastAPI   | OAuth2, Firebase       |
| Config     | pydantic-settings | Dynaconf, Environs     |
| Deployment | Docker            | Pulumi, ECS, Cloud Run |

---

## 🧠 Recommended Practices

* Always use **async DB clients** to avoid blocking the event loop.
* Avoid `time.sleep()` — use `await asyncio.sleep()`.
* Keep **endpoints slim** — delegate logic to `services/`.
* Validate everything in **Pydantic models**, not route logic.
* Use **dependency injection** (`Depends`) for shared logic (DB, rate limiters, auth).
* Configure structured logs and metrics early — it's harder later.
* Follow semantic versioning for template updates.

---

## 📜 License

MIT License © 2025 [helioLJ]

You're free to fork, modify, and use Pyforge in commercial or open-source projects.
Just keep the license notice and share improvements if you can 💡

---

## 💬 Contributing

Contributions welcome!

1. Fork the repo
2. Create a feature branch (`feat/something`)
3. Follow the code style (`uv run ruff format .`)
4. Add tests for new features
5. Submit a PR

> For large contributions, open an issue first to discuss design direction.

---

## 🧩 Summary

| Category     | Tool              | Notes                          |
| ------------ | ----------------- | ------------------------------ |
| Package Mgmt | `uv`              | Fast, reproducible, modern     |
| Framework    | `FastAPI`         | Async, type-safe web framework |
| ORM          | `SQLAlchemy`      | Async ORM with migrations      |
| Validation   | `Pydantic v2`     | Type-driven schemas            |
| Logging      | `structlog`       | JSON structured logging         |
| Lint/Format  | `Ruff`            | Unified code quality tool      |
| Testing      | `pytest`, `httpx` | Async testing                  |
| CI/CD        | GitHub Actions    | Optional, modular              |
| Deployment   | Docker            | Production ready               |
