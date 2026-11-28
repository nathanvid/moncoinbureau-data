-include .env
export

ETAPE ?= tout

.PHONY: install up down logs psql run test test-db lint format dbt-debug dbt-run dbt-test

install:
	uv sync

up:
	docker compose up -d

down:
	docker compose down

logs:
	docker compose logs -f

psql:
	docker compose exec postgres psql -U $${POSTGRES_USER:-mcb} -d $${POSTGRES_DB:-mcb}

run:
	uv run python -m mcb_data $(ETAPE)

test:
	uv run pytest

test-db:
	uv run pytest -m db

lint:
	uv run ruff check src tests
	uv run ruff format --check src tests

format:
	uv run ruff format src tests
	uv run ruff check --fix src tests

dbt-debug:
	uv run dbt debug --project-dir dbt --profiles-dir dbt

dbt-run:
	uv run dbt run --project-dir dbt --profiles-dir dbt

dbt-test:
	uv run dbt test --project-dir dbt --profiles-dir dbt
