import csv
import hashlib
import json
import math
import os
import re
import subprocess
from decimal import Decimal


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def load_jsonl(path):
    items = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                items.append(json.loads(line))
    return items


def read_csv_rows(path):
    with open(path, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader), reader.fieldnames or []


def normalize_scalar(value):
    if value is None:
        return ""
    value = str(value).strip()
    lowered = value.lower()
    if lowered in {"null", "none", "nan"}:
        return ""
    try:
        number = Decimal(value.replace(",", ""))
        return f"{number.normalize()}"
    except Exception:
        return value


def sort_key_for_row(row, ordered_columns):
    return tuple(normalize_scalar(row.get(column, "")) for column in ordered_columns)


def compare_rows(pred_rows, gold_rows, columns, ignore_order, tolerance):
    if len(pred_rows) != len(gold_rows):
        return False

    if ignore_order:
        pred_rows = sorted(pred_rows, key=lambda row: sort_key_for_row(row, columns))
        gold_rows = sorted(gold_rows, key=lambda row: sort_key_for_row(row, columns))

    for pred_row, gold_row in zip(pred_rows, gold_rows):
        for column in columns:
            pred_value = normalize_scalar(pred_row.get(column, ""))
            gold_value = normalize_scalar(gold_row.get(column, ""))
            if pred_value == gold_value:
                continue
            try:
                if math.isclose(float(pred_value), float(gold_value), abs_tol=tolerance):
                    continue
            except Exception:
                pass
            return False
    return True


def compare_rows_by_index(pred_rows, gold_rows, gold_columns, pred_columns, ignore_order, tolerance):
    if len(pred_columns) != len(gold_columns):
        return False

    pred_projected = []
    gold_projected = []
    for pred_row in pred_rows:
        pred_projected.append({str(index): pred_row.get(column, "") for index, column in enumerate(pred_columns)})
    for gold_row in gold_rows:
        gold_projected.append({str(index): gold_row.get(column, "") for index, column in enumerate(gold_columns)})

    columns = [str(index) for index in range(len(gold_columns))]
    return compare_rows(pred_projected, gold_projected, columns, ignore_order, tolerance)


def table_match(
    pred_csv,
    gold_csv,
    required_columns=None,
    condition_columns=None,
    ignore_order=False,
    tolerance=1e-2,
    allow_header_mismatch=False,
    compare_by_index_when_header_mismatch=True,
):
    pred_rows, pred_header = read_csv_rows(pred_csv)
    gold_rows, gold_header = read_csv_rows(gold_csv)

    if allow_header_mismatch and not required_columns and not condition_columns:
        if not compare_by_index_when_header_mismatch:
            return 0
        return 1 if compare_rows_by_index(pred_rows, gold_rows, gold_header, pred_header, ignore_order, tolerance) else 0

    if required_columns:
        columns = required_columns
    elif condition_columns:
        columns = [gold_header[index] for index in condition_columns]
    else:
        columns = gold_header

    if not all(column in pred_header for column in columns):
        return 0

    pred_projected = [{column: row.get(column, "") for column in columns} for row in pred_rows]
    gold_projected = [{column: row.get(column, "") for column in columns} for row in gold_rows]
    return 1 if compare_rows(pred_projected, gold_projected, columns, ignore_order, tolerance) else 0


def table_match_value_only(pred_csv, gold_csv, ignore_order=False, tolerance=1e-2):
    """
    Compara apenas os valores retornados (ignora nomes de colunas).
    Mantém alinhamento por posição de coluna e quantidade de linhas/colunas.
    """
    pred_rows, pred_header = read_csv_rows(pred_csv)
    gold_rows, gold_header = read_csv_rows(gold_csv)
    return 1 if compare_rows_by_index(pred_rows, gold_rows, gold_header, pred_header, ignore_order, tolerance) else 0


def string_match(pred, gold, conj="or", exclude=None):
    exclude = exclude or []
    if not isinstance(gold, list):
        gold = [gold]
    pred_lower = pred.lower()
    if any(item.lower() in pred_lower for item in exclude):
        return 0
    checks = [item.lower() in pred_lower for item in gold]
    return 1 if (all(checks) if conj == "and" else any(checks)) else 0


def number_match(pred, gold, percentage=False, precision=4, conj="or"):
    if not isinstance(gold, list):
        gold = [gold]

    matches = re.findall(r"\b\d+(?:,\d{3})*(?:\.\d+)?%?", pred)
    if not matches:
        return 0

    converted = []
    for item in matches:
        item = item.replace(",", "")
        if item.endswith("%"):
            converted.append(float(item[:-1]) / 100)
        else:
            converted.append(float(item))

    targets = []
    for item in gold:
        item = str(item).replace(",", "")
        value = float(item[:-1]) / 100 if item.endswith("%") else float(item)
        targets.append(value)
        if percentage:
            targets.append(value * 100)

    def within(target):
        return any(abs(candidate - target) <= 10 ** (-precision) for candidate in converted)

    checks = [within(target) for target in targets]
    return 1 if (all(checks) if conj == "and" else any(checks)) else 0


def postgres_env_from_config(config):
    db = config["database"]
    password = os.environ.get(db["password_env"], "")
    env = os.environ.copy()
    env["PGPASSWORD"] = password
    return env


def psql_base_command(config):
    db = config["database"]
    docker = config.get("docker", {})
    if docker.get("container_name"):
        return [
            "docker",
            "exec",
            "-i",
            str(docker["container_name"]),
            "psql",
            "-U",
            str(db["user"]),
            "-d",
            str(db["dbname"]),
            "-v",
            "ON_ERROR_STOP=1",
            "--csv",
            "-f",
            "-",
        ]
    return [
        "psql",
        "-h",
        str(db["host"]),
        "-p",
        str(db["port"]),
        "-U",
        str(db["user"]),
        "-d",
        str(db["dbname"]),
        "-v",
        "ON_ERROR_STOP=1",
        "--csv",
        "-f",
        "-",
    ]


def run_sql_to_csv(config, sql_text, output_path, timeout_seconds):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    command = psql_base_command(config)
    db_cfg = config.get("database", {})
    statement_timeout_ms = db_cfg.get("statement_timeout_ms")
    if statement_timeout_ms is None:
        statement_timeout_ms = int(max(1, timeout_seconds) * 1000)
    try:
        statement_timeout_ms = int(statement_timeout_ms)
    except Exception:
        statement_timeout_ms = int(max(1, timeout_seconds) * 1000)

    sql_payload = sql_text
    env = postgres_env_from_config(config)
    if statement_timeout_ms > 0:
        existing_pgoptions = str(env.get("PGOPTIONS", "")).strip()
        timeout_opt = f"-c statement_timeout={statement_timeout_ms}"
        env["PGOPTIONS"] = f"{existing_pgoptions} {timeout_opt}".strip() if existing_pgoptions else timeout_opt

    with open(output_path, "w", encoding="utf-8") as handle:
        try:
            completed = subprocess.run(
                command,
                input=sql_payload,
                env=env,
                stdout=handle,
                stderr=subprocess.PIPE,
                text=True,
                timeout=timeout_seconds,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return 124, f"Query timed out after {timeout_seconds} seconds"
    return completed.returncode, completed.stderr.strip()


def write_json(path, payload):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, ensure_ascii=True)


def write_jsonl(path, items):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        for item in items:
            handle.write(json.dumps(item, ensure_ascii=True) + "\n")
