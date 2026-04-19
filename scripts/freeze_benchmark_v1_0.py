#!/usr/bin/env python3
import argparse
import os
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, sha256_file, write_json


def file_info(path):
    abs_path = os.path.join(ROOT, path)
    return {
        "path": path,
        "sha256": sha256_file(abs_path),
        "size_bytes": os.path.getsize(abs_path),
    }


def main():
    parser = argparse.ArgumentParser(description="Freeze benchmark v1.0 manifest.")
    parser.add_argument("--output", default=os.path.join(ROOT, "manifests", "benchmark_v1_0.json"))
    args = parser.parse_args()

    lite_tasks = load_jsonl(os.path.join(ROOT, "tasks", "tasks.jsonl"))
    agent_tasks = load_jsonl(os.path.join(ROOT, "tasks", "agent_tasks.jsonl"))
    protocol = load_json(os.path.join(ROOT, "manifests", "protocol_v1.json"))

    payload = {
        "benchmark_id": "benchmark_v1.0",
        "frozen_at": datetime.now(timezone.utc).isoformat(),
        "scope": {
            "database": "postgres_local",
            "model_policy": "local_only",
            "evaluation": "local_only",
        },
        "counts": {
            "lite_total": len([task for task in lite_tasks if task.get("mode", "lite") == "lite"]),
            "agentic_total": len([task for task in agent_tasks if task.get("mode") == "agent"]),
            "total_tasks": len(lite_tasks) + len(agent_tasks),
        },
        "protocol": protocol,
        "artifacts": {
            "tasks": file_info("tasks/tasks.jsonl"),
            "agent_tasks": file_info("tasks/agent_tasks.jsonl"),
            "tasks_dev": file_info("tasks/tasks.dev.jsonl"),
            "tasks_test": file_info("tasks/tasks.test.jsonl"),
            "agent_tasks_dev": file_info("tasks/agent_tasks.dev.jsonl"),
            "agent_tasks_test": file_info("tasks/agent_tasks.test.jsonl"),
            "gold_eval_jsonl": file_info("gold/spider2lite_eval.jsonl"),
            "protocol": file_info("manifests/protocol_v1.json"),
            "schema_apply": file_info("sql/v1_0/apply_v1_0.sql"),
            "schema_base": file_info("sql/v1_0/001_base_schema_seed.sql"),
            "schema_ext": file_info("sql/v1_0/002_phase2_extensions.sql"),
        },
    }
    write_json(args.output, payload)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
