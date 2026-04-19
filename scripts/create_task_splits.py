#!/usr/bin/env python3
import argparse
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, write_jsonl


def split_items(items, dev_ratio, seed):
    shuffled = list(items)
    random.Random(seed).shuffle(shuffled)
    cut = int(len(shuffled) * dev_ratio)
    return shuffled[:cut], shuffled[cut:]


def materialize_split(protocol, split_key):
    split_cfg = protocol["splits"][split_key]
    source_path = os.path.join(ROOT, split_cfg["source"])
    dev_output = os.path.join(ROOT, split_cfg["dev_output"])
    test_output = os.path.join(ROOT, split_cfg["test_output"])
    seed = int(protocol["splits"]["seed"])
    dev_ratio = float(split_cfg["dev_ratio"])

    items = load_jsonl(source_path)
    dev_items, test_items = split_items(items, dev_ratio, seed)
    write_jsonl(dev_output, dev_items)
    write_jsonl(test_output, test_items)
    print(
        f"[{split_key}] source={source_path} total={len(items)} "
        f"dev={len(dev_items)} test={len(test_items)} seed={seed}"
    )


def main():
    parser = argparse.ArgumentParser(description="Create deterministic dev/test task splits from protocol.")
    parser.add_argument(
        "--protocol",
        default=os.path.join(ROOT, "manifests", "protocol_v1.json"),
        help="Path to protocol JSON.",
    )
    args = parser.parse_args()

    protocol = load_json(args.protocol)
    materialize_split(protocol, "lite")
    materialize_split(protocol, "agentic")


if __name__ == "__main__":
    main()

