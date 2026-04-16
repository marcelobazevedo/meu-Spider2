#!/usr/bin/env python3
import argparse
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_jsonl


def write_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def copy_workspace_doc(source, target):
    if source.suffix.lower() in {".xlsx", ".jpeg", ".jpg", ".png"}:
        note_target = target.with_suffix(target.suffix + ".note.txt")
        note = "\n".join(
            [
                f"Original binary asset: {source.name}",
                "This file is binary and should be treated as a visual or spreadsheet reference.",
                "Use the surrounding workspace docs and the task instructions to infer how it relates to the task.",
            ]
        )
        write_text(note_target, note)
        return note_target.name

    shutil.copy2(source, target)
    return target.name


def main():
    parser = argparse.ArgumentParser(description="Prepare per-task workspaces for agentic runs.")
    parser.add_argument("--tasks", required=True)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()

    tasks = [item for item in load_jsonl(args.tasks) if item.get("mode") == "agent"]
    workspace_root = Path(args.output_dir) / "workspaces"
    if workspace_root.exists():
        shutil.rmtree(workspace_root)
    workspace_root.mkdir(parents=True, exist_ok=True)

    for task in tasks:
        task_root = workspace_root / task["task_id"]
        docs_root = task_root / "docs"
        docs_root.mkdir(parents=True, exist_ok=True)

        copied_docs = []
        for relative_doc in task.get("workspace_docs", []):
            source = Path(ROOT) / relative_doc
            target = docs_root / Path(relative_doc).name
            if source.exists():
                copied_name = copy_workspace_doc(source, target)
                copied_docs.append(str((docs_root / copied_name).relative_to(task_root)))

        task_md = "\n".join(
            [
                f"# {task['task_id']}",
                "",
                "## Question",
                task["question"],
                "",
                "## Expected Artifact",
                task["output_artifact"],
                "",
                "## Relevant Tables",
                ", ".join(task.get("tables", [])),
                "",
                "## Available Docs",
                *[f"- {path}" for path in copied_docs],
            ]
        )
        write_text(task_root / "task.md", task_md)
        write_text(task_root / "task.json", json.dumps(task, ensure_ascii=False, indent=2))

        manifest = {
            "task_id": task["task_id"],
            "question": task["question"],
            "available_docs": copied_docs,
            "output_artifact": task["output_artifact"],
            "tables": task.get("tables", []),
        }
        write_text(task_root / "workspace_manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2))
        print(f"Prepared {task_root}")


if __name__ == "__main__":
    main()
