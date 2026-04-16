#!/usr/bin/env python3
import argparse
import os
import subprocess
import sys
import time

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(command, cwd=None):
    print(f"$ {' '.join(command)}")
    completed = subprocess.run(command, cwd=cwd, check=False)
    if completed.returncode != 0:
        raise SystemExit(completed.returncode)


def wait_for_postgres(project_root, container_name, attempts=30, delay=2):
    for _ in range(attempts):
        completed = subprocess.run(
            ["docker", "exec", container_name, "pg_isready", "-U", "postgres", "-d", "meu_spider2"],
            cwd=project_root,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        if completed.returncode == 0:
            return
        time.sleep(delay)
    raise SystemExit("Postgres container did not become ready in time.")


def uv_python(project_root):
    return ["uv", "run", "python"]


def main():
    parser = argparse.ArgumentParser(description="Run the local PostgreSQL benchmark end to end with uv.")
    parser.add_argument("--project-root", default=PROJECT_ROOT, help="Path to meu-Spider2 project root.")
    parser.add_argument("--config", default=os.path.join(PROJECT_ROOT, "config.json"), help="Path to benchmark config.")
    parser.add_argument("--tasks", default=os.path.join(PROJECT_ROOT, "tasks", "tasks.jsonl"), help="Path to tasks JSONL.")
    parser.add_argument("--agent-tasks", default=os.path.join(PROJECT_ROOT, "tasks", "agent_tasks.jsonl"), help="Path to agent task JSONL.")
    parser.add_argument("--run-id", default="run_001", help="Run identifier.")
    parser.add_argument("--model", default="ministral-3:14b", help="Ollama model name.")
    parser.add_argument("--shots", default="few", choices=["zero", "few"], help="Prompt mode.")
    parser.add_argument("--skip-docker", action="store_true", help="Do not run docker compose up.")
    parser.add_argument("--skip-gold", action="store_true", help="Do not regenerate gold outputs.")
    parser.add_argument("--skip-predict", action="store_true", help="Do not generate predictions.")
    parser.add_argument("--skip-eval", action="store_true", help="Do not evaluate predictions.")
    parser.add_argument("--agentic", action="store_true", help="Run the predictions using agentic loop.")
    parser.add_argument("--eval-backend", default="local", choices=["local"], help="Evaluation backend for lite mode.")
    args = parser.parse_args()

    active_tasks = args.agent_tasks if args.agentic else args.tasks
    predictions_dir = os.path.join(PROJECT_ROOT, "predictions", args.run_id)
    results_dir = os.path.join(PROJECT_ROOT, "results", args.run_id)
    scripts_dir = os.path.join(PROJECT_ROOT, "scripts")
    os.makedirs(predictions_dir, exist_ok=True)
    os.makedirs(results_dir, exist_ok=True)

    if not args.skip_docker:
        run(["docker", "compose", "up", "-d"], cwd=args.project_root)
        wait_for_postgres(args.project_root, "meu-spider2-postgres")

    if not args.skip_gold:
        if args.agentic:
            print("Skipping lite gold export for agentic tasks.")
        else:
            run(uv_python(args.project_root) + [os.path.join(scripts_dir, "export_gold.py"), "--config", args.config, "--tasks", active_tasks], cwd=args.project_root)

    if not args.skip_predict:
        pred_script = "generate_agentic_ollama.py" if args.agentic else "generate_predictions_ollama.py"
        if args.agentic:
            run(
                uv_python(args.project_root) + [
                    os.path.join(scripts_dir, "prepare_agentic_workspace.py"),
                    "--tasks",
                    active_tasks,
                    "--output-dir",
                    predictions_dir,
                ],
                cwd=args.project_root,
            )
        script_args = [
            os.path.join(scripts_dir, pred_script),
            "--config",
            args.config,
            "--tasks",
            active_tasks,
            "--output-dir",
            predictions_dir,
            "--model",
            args.model,
        ]
        if not args.agentic:
            script_args.extend(["--shots", args.shots])

        run(
            uv_python(args.project_root) + script_args,
            cwd=args.project_root,
        )

    if not args.skip_eval:
        if args.agentic:
            eval_script = os.path.join(scripts_dir, "evaluate_agent.py")
            print("Using artifact-based evaluate_agent backend for agentic mode.")
        else:
            eval_script = os.path.join(scripts_dir, "evaluate_sql.py")
            print(f"Using {args.eval_backend} evaluation backend for lite mode.")

        run(
            uv_python(args.project_root) + [
                eval_script,
                "--config",
                args.config,
                "--tasks",
                active_tasks,
                "--predictions-dir",
                predictions_dir,
                "--results-dir",
                results_dir,
            ],
            cwd=args.project_root,
        )
        run(uv_python(args.project_root) + [os.path.join(scripts_dir, "report_results.py"), "--results-dir", results_dir], cwd=args.project_root)


if __name__ == "__main__":
    main()
