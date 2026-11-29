.PHONY: setup lint test run app

setup:
	uv sync

lint:
	uv run ruff check src scripts tests

test:
	uv run pytest -v

run:
	uv run python scripts/run_review_pipeline.py --config configs/review_pipeline.yaml

app:
	uv run python scripts/launch_gradio.py --config configs/review_pipeline.yaml
