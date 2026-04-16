# Task Schema

Suggested `tasks.jsonl` shape for `lite` mode:

```json
{"task_id":"pg_001","mode":"lite","question":"Which 10 customers generated the most revenue in 2024?","schemas":["public"],"tables":["orders","customers","order_items"],"docs":[],"gold_sql":"SELECT ...","gold_result_path":"benchmark/gold/pg_001.csv","difficulty":"medium","tags":["aggregation","join","date"]}
```

Suggested `tasks.jsonl` shape for `agent` mode:

```json
{"task_id":"pg_agent_001","mode":"agent","question":"Add a daily revenue mart grouped by country and channel.","repo_path":"analytics/","schemas":["analytics","raw"],"tables":["orders","customers"],"docs":["docs/metrics.md"],"expected_artifact":"benchmark/gold/pg_agent_001.json","evaluator":"benchmark/eval/pg_agent_001.py","difficulty":"hard","tags":["dbt","transformation"]}
```

Required fields:

- `task_id`
- `mode`
- `question`
- `difficulty`
- `source_snapshot`

Recommended fields:

- `schemas`
- `tables`
- `docs`
- `tags`
- `gold_sql`
- `gold_result_path`
- `evaluator`
- `comparison_params`

Use stable IDs and keep each task self-contained enough for reruns.
