.PHONY: up tasks gold experiment predict eval report all

RUN_ID ?= run_001
MODEL ?= ministral-3:14b

up:
	docker compose up -d

tasks:
	uv run python -B scripts/generate_benchmark_tasks.py

gold:
	uv run python scripts/export_gold.py --config config.json --tasks tasks/tasks.jsonl

experiment:
	uv run python scripts/run_experiment.py --run-id $(RUN_ID) --model $(MODEL)

predict:
	uv run python scripts/generate_predictions_ollama.py --config config.json --tasks tasks/tasks.jsonl --output-dir predictions/$(RUN_ID) --model $(MODEL)

eval:
	uv run python scripts/evaluate_sql.py --config config.json --tasks tasks/tasks.jsonl --predictions-dir predictions/$(RUN_ID) --results-dir results/$(RUN_ID)

report:
	uv run python scripts/report_results.py --results-dir results/$(RUN_ID)

all:
	bash ./run_all.sh
