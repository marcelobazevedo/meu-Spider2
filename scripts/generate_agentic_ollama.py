#!/usr/bin/env python3
import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path
from datetime import datetime, timezone
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, run_sql_to_csv, write_json


def load_prompt():
    prompt_path = Path(ROOT) / "prompts" / "agent_artifact_system_prompt.txt"
    return prompt_path.read_text(encoding="utf-8")


def build_initial_prompt(task, workspace_root):
    docs_dir = workspace_root / "docs"
    docs_listing = []
    if docs_dir.exists():
        docs_listing = [f"- docs/{path.name}" for path in sorted(docs_dir.iterdir()) if path.is_file()]

    payload = [
        load_prompt(),
        "",
        f"Task ID: {task['task_id']}",
        f"Question: {task['question']}",
        f"Expected output artifact: {task['output_artifact']}",
        f"Relevant tables: {', '.join(task.get('tables', []))}",
        "",
        "Available workspace files:",
        "- task.md",
        "- task.json",
        "- workspace_manifest.json",
        *docs_listing,
        "",
        "Use read_file before guessing schema or business mappings.",
    ]
    return "\n".join(payload)

def run_sql_action(sql, config, task_dir):
    try:
        tmp_csv = os.path.join(task_dir, "tmp_query.csv")
        code, stderr = run_sql_to_csv(config, sql, tmp_csv, timeout_seconds=10)
        if code != 0:
            return f"Execution Error: {stderr}"
        
        out = []
        with open(tmp_csv, 'r') as f:
            for i, line in enumerate(f):
                if i > 25:
                    out.append("... (truncated)")
                    break
                out.append(line.strip())
        if not out or (len(out) == 1 and out[0] == ""):
            return "0 rows returned"
        return "\n".join(out)
    except Exception as e:
        return f"Error: {e}"


def read_file_action(relative_path, workspace_root):
    candidate = (workspace_root / relative_path).resolve()
    if workspace_root.resolve() not in candidate.parents and candidate != workspace_root.resolve():
        return "Error: path outside workspace"
    if not candidate.exists() or not candidate.is_file():
        return f"Error: file not found: {relative_path}"
    return candidate.read_text(encoding="utf-8")


def write_failure(task_dir, task_id, status, detail, transcript, started_at, completed_at, duration_seconds):
    payload = {
        "task_id": task_id,
        "status": status,
        "detail": detail,
        "transcript_path": str((Path(task_dir) / "transcript.json").name),
        "started_at": started_at,
        "completed_at": completed_at,
        "generation_time_seconds": duration_seconds,
    }
    write_json(os.path.join(task_dir, "status.json"), payload)
    write_json(os.path.join(task_dir, "transcript.json"), transcript)


def write_success(task_dir, task_id, artifact_path, transcript, started_at, completed_at, duration_seconds):
    payload = {
        "task_id": task_id,
        "status": "completed",
        "artifact_path": artifact_path,
        "transcript_path": str((Path(task_dir) / "transcript.json").name),
        "started_at": started_at,
        "completed_at": completed_at,
        "generation_time_seconds": duration_seconds,
    }
    write_json(os.path.join(task_dir, "status.json"), payload)
    write_json(os.path.join(task_dir, "transcript.json"), transcript)


def parse_action(text):
    action_match = re.search(r"Action\s*:\s*(read_file|run_sql|submit_artifact)", text, re.IGNORECASE)
    input_match = re.search(r"Action[_\s]*Input\s*:\s*(.*)", text, re.IGNORECASE | re.DOTALL)
    if action_match and input_match:
        action = action_match.group(1).lower()
        action_input = input_match.group(1).strip()
        if action_input.startswith("```sql"):
            action_input = action_input[6:]
        elif action_input.startswith("```"):
            action_input = action_input[3:]
        if action_input.endswith("```"):
            action_input = action_input[:-3]
        return action, action_input.strip()

    try:
        payload = json.loads(text)
        action = str(payload.get("action", "")).strip().lower()
        if action in {"read_file", "run_sql", "submit_artifact"}:
            action_input = payload.get("action_input", payload.get("input", ""))
            if not isinstance(action_input, str):
                action_input = json.dumps(action_input, ensure_ascii=False)
            return action, action_input.strip()
    except Exception:
        pass
    return None, None

def ollama_chat(model, messages, temperature):
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": 400,
            "stop": ["Observation:", "Observation", " Observation"]
        }
    }
    req = urllib.request.Request(
        "http://localhost:11434/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return body["message"]["content"].strip()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--tasks", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--model", default="ministral-3:14b")
    args = parser.parse_args()

    config = load_json(args.config)
    tasks = load_jsonl(args.tasks)
    temperature = config.get("model", {}).get("temperature", 0.0)
    max_steps = config.get("agent", {}).get("max_steps", 5)
    os.makedirs(args.output_dir, exist_ok=True)
    workspace_root = Path(args.output_dir) / "workspaces"

    for task in tasks:
        if task.get("mode") != "agent":
            continue

        task_dir = Path(args.output_dir) / task["task_id"]
        task_dir.mkdir(parents=True, exist_ok=True)
        target = task_dir / task["output_artifact"]
        status_path = task_dir / "status.json"
        if target.exists() and status_path.exists():
            continue

        print(f"--- Starting Agentic Eval for {task['task_id']} ---")
        started_dt = datetime.now(timezone.utc)
        started_perf = time.perf_counter()
        task_workspace = workspace_root / task["task_id"]
        prompt = build_initial_prompt(task, task_workspace)
        messages = [{"role": "system", "content": prompt}, {"role": "user", "content": "Begin your investigation and emit your first Thought and Action."}]
        transcript = []
        completed = False

        for step in range(max_steps):
            if step == max_steps - 1:
                messages.append(
                    {
                        "role": "user",
                        "content": (
                            "Final step: you must output Action: submit_artifact with Action_Input JSON "
                            "containing path and content."
                        ),
                    }
                )
            reply = ollama_chat(args.model, messages, temperature)
            print(f"> Step {step + 1}")
            print(reply)
            transcript.append({"step": step + 1, "assistant": reply})
            messages.append({"role": "assistant", "content": reply})

            action, action_input = parse_action(reply)
            if action == "submit_artifact":
                artifact_path = task["output_artifact"]
                artifact_content = action_input
                try:
                    artifact = json.loads(action_input)
                    if isinstance(artifact, dict) and "path" in artifact and "content" in artifact:
                        artifact_path = str(artifact["path"])
                        artifact_content = artifact["content"]
                    else:
                        artifact_content = artifact
                except Exception:
                    artifact_content = action_input

                if artifact_path != task["output_artifact"]:
                    observation = f"Observation: Artifact path must be exactly {task['output_artifact']}."
                    messages.append({"role": "user", "content": observation})
                    transcript.append({"observation": observation})
                    continue

                if not isinstance(artifact_content, str):
                    artifact_content = json.dumps(artifact_content, ensure_ascii=False)
                target.write_text(artifact_content, encoding="utf-8")
                completed_dt = datetime.now(timezone.utc)
                generation_time = round(time.perf_counter() - started_perf, 6)
                write_success(
                    task_dir,
                    task["task_id"],
                    artifact_path,
                    transcript,
                    started_dt.isoformat(),
                    completed_dt.isoformat(),
                    generation_time,
                )
                print(">> Submitting artifact!")
                completed = True
                break
            elif action == "run_sql":
                print(f">> Executing SQL: {action_input}")
                obs = run_sql_action(action_input, config, str(task_dir))
                first_token = obs.split()[0] if obs else "empty"
                print(f">> Observation: {first_token}... ")
                transcript.append({"action": "run_sql", "input": action_input, "observation": obs})
                messages.append({"role": "user", "content": f"Observation:\n{obs}\n\nNow provide your next Thought and Action."})
            elif action == "read_file":
                obs = read_file_action(action_input, task_workspace)
                transcript.append({"action": "read_file", "input": action_input, "observation": obs})
                messages.append({"role": "user", "content": f"Observation:\n{obs}\n\nNow provide your next Thought and Action."})
            else:
                observation = "Observation: Invalid format. You must provide Thought, Action, and Action_Input using one of read_file, run_sql, or submit_artifact."
                transcript.append({"observation": observation})
                messages.append({"role": "user", "content": observation})

        if not completed:
            completed_dt = datetime.now(timezone.utc)
            generation_time = round(time.perf_counter() - started_perf, 6)
            write_failure(
                task_dir,
                task["task_id"],
                "max_steps_exceeded",
                "Agent did not submit a valid artifact within the allowed steps.",
                transcript,
                started_dt.isoformat(),
                completed_dt.isoformat(),
                generation_time,
            )
            print(f"Agent failed for {task['task_id']}\n")
        else:
            print(f"Wrote {target}\n")

if __name__ == "__main__":
    main()
