# FastAPI Shop API and Telegram Bot

A Python learning project that combines an asynchronous FastAPI product API with a small Aiogram 3 Telegram bot. It uses SQLAlchemy's async ORM and SQLite by default, with PostgreSQL available through configuration.

**Keywords:** FastAPI shop API, Python async SQLAlchemy, Aiogram Telegram bot, SQLite, PostgreSQL, REST API.

## Current features

- `GET /health` — service health.
- `GET /api/v1/` — API v1 welcome response.
- `GET /api/v1/shop/products` — products that have stock.
- Telegram `/start` and `/help` commands when `BOT_TOKEN` is configured.
- The database is initialized on API startup. Product creation and order workflows are not implemented yet.

## Requirements

- Python 3.11 or newer.
- A Telegram bot token from [@BotFather](https://t.me/BotFather) to enable polling; without it the HTTP API still runs.
- SQLite is the default database. To use PostgreSQL, set a SQLAlchemy async URL and install the included `asyncpg` dependency.

## Install and run

```bash
git clone https://github.com/Svyatoslav-33/sites_practic-fastapi_aiogram_practic.git
cd sites_practic-fastapi_aiogram_practic
python -m venv .venv
```

Activate the virtual environment (`source .venv/bin/activate` on Linux/macOS, or `.venv\Scripts\Activate.ps1` in PowerShell), then install:

```bash
python -m pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` if you want to enable the bot or change the database URL. Keep real credentials out of Git.

```bash
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000/docs> for interactive API documentation, or check <http://127.0.0.1:8000/health>.

## Development

```bash
python -m pip install -r requirements-dev.txt
pytest
```

The tests use an in-memory SQLite database and do not require a bot token or PostgreSQL.

## Русский

Учебный проект: асинхронный API каталога на FastAPI и SQLAlchemy, а также Telegram-бот на Aiogram 3. По умолчанию используется SQLite. API показывает товары в наличии; создание товаров и заказов пока не реализовано. Бот отвечает на `/start` и `/help`, если задан `BOT_TOKEN`.