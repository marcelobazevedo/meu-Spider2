#!/usr/bin/env python3
import argparse
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_jsonl, write_jsonl


def stratified_sample(items, by_key, per_group, seed):
    random.seed(seed)
    grouped = {}
    for item in items:
        grouped.setdefault(item.get(by_key, "unknown"), []).append(item)

    sample = []
    for key in sorted(grouped.keys()):
        rows = grouped[key]
        random.shuffle(rows)
        sample.extend(rows[: min(per_group, len(rows))])
    return sample


def main():
    parser = argparse.ArgumentParser(description="Generate stratified human review sample.")
    parser.add_argument("--lite-tasks", default=os.path.join(ROOT, "tasks", "tasks.jsonl"))
    parser.add_argument("--agent-tasks", default=os.path.join(ROOT, "tasks", "agent_tasks.jsonl"))
    parser.add_argument("--output", default=os.path.join(ROOT, "manifests", "human_review_v1_0_sample.jsonl"))
    parser.add_argument("--seed", type=int, default=20260416)
    args = parser.parse_args()

    lite = [task for task in load_jsonl(args.lite_tasks) if task.get("mode", "lite") == "lite"]
    agent = [task for task in load_jsonl(args.agent_tasks) if task.get("mode") == "agent"]

    lite_sample = stratified_sample(lite, "difficulty", per_group=6, seed=args.seed)
    agent_sample = stratified_sample(agent, "difficulty", per_group=4, seed=args.seed + 1)

    rows = []
    for task in lite_sample:
        rows.append(
            {
                "track": "lite",
                "task_id": task["task_id"],
                "difficulty": task.get("difficulty"),
                "question": task.get("question"),
                "gold_sql": task.get("gold_sql"),
                "gold_result_path": task.get("gold_result_path"),
                "review_status": "pending_human_review",
                "review_notes": "",
            }
        )
    for task in agent_sample:
        rows.append(
            {
                "track": "agentic",
                "task_id": task["task_id"],
                "difficulty": task.get("difficulty"),
                "question": task.get("question"),
                "gold_sql": task.get("gold_sql"),
                "output_artifact": task.get("output_artifact"),
                "review_status": "pending_human_review",
                "review_notes": "",
            }
        )

    write_jsonl(args.output, rows)
    print(f"Wrote {args.output} ({len(rows)} samples)")


if __name__ == "__main__":
    main()
