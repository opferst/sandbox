.PHONY: up down fmt lint type test seed demo

up:
	docker compose up --build -d

down:
	docker compose down -v

fmt:
	cd core && ruff format .

lint:
	cd core && ruff check .

type:
	cd core && mypy core

test:
	cd core && pytest -q ../tests

seed:
	python scripts/seed_db.py && python scripts/demo_data_builder.py

demo:
	python scripts/sample_run.py
