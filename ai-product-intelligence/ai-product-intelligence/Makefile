.PHONY: setup run-local test lint fmt

PY := python3

setup:
	$(PY) -m venv .venv && . .venv/bin/activate && pip install -U pip wheel
	. .venv/bin/activate && pip install -r requirements.txt
	@echo "Run 'source .venv/bin/activate' to enter venv."

run-local:
	@echo "Starting services locally (gateway only + inproc stubs)..."
	. .venv/bin/activate && uvicorn gateway.main:app --reload --port 8080

test:
	. .venv/bin/activate && pytest -q

lint:
	. .venv/bin/activate && ruff check .

fmt:
	. .venv/bin/activate && ruff check --fix . && black .
