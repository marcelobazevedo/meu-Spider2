#!/usr/bin/env python3
import argparse
import json
import os
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, sha256_file, write_json


def main():
    parser = argparse.ArgumentParser(description="Create a concrete run manifest from the example template.")
    parser.add_argument("--template", required=True, help="Manifest template JSON.")
    parser.add_argument("--tasks", required=True, help="Task JSONL path.")
    parser.add_argument("--predictions-dir", required=True, help="Predictions directory for this run.")
    parser.add_argument("--results-dir", required=True, help="Results directory for this run.")
    parser.add_argument("--output", required=True, help="Output manifest path.")
    args = parser.parse_args()

    manifest = load_json(args.template)
    manifest["task_file"] = args.tasks
    manifest["task_file_sha256"] = sha256_file(args.tasks)
    manifest["predictions_dir"] = args.predictions_dir
    manifest["results_dir"] = args.results_dir
    manifest["evaluation_timestamp"] = datetime.now(timezone.utc).isoformat()
    write_json(args.output, manifest)
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
