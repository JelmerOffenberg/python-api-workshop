.PHONY: install run sync
install:
	uv sync
sync:
	uv sync
run:
	uv run uvicorn main:app --reload --port 8080
