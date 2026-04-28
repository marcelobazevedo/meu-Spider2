#!/usr/bin/env python3
import csv
import json
import os
import re
import sys
import argparse
import pandas as pd
from pathlib import Path

# Adiciona o diretório raiz ao sys.path para importar eval_utils
ROOT = Path(__file__).parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from eval_utils import load_json, run_sql_to_csv

# Anos candidatos para tentativa (mais recentes primeiro)
FALLBACK_YEARS = [2025, 2024, 2023, 2022, 2021, 2020]


def csv_has_data(path: str) -> bool:
    """Retorna True se o CSV existir e tiver ao menos uma linha de dados (além do header)."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader)  # pula header
            row = next(reader, None)
            return row is not None and any(cell.strip() for cell in row)
    except Exception:
        return False


def run_and_check(config, sql: str, gold_path: str) -> bool:
    """Executa o SQL e retorna True se o resultado tiver dados."""
    rc, _ = run_sql_to_csv(config, sql, gold_path, timeout_seconds=10)
    if rc != 0:
        return False
    return csv_has_data(gold_path)


def redefine_question(question: str, sql: str, config: dict, gold_path: str):
    """
    Tenta ajustar o ano nas perguntas/SQL que retornaram resultados vazios.
    Substitui o ano mencionado pelo mais recente que tenha dados.
    Retorna (question_final, sql_final) se encontrar dados, ou (None, None).
    """
    # Detecta referência a um ano absoluto no SQL (ex: 2026, 2025...)
    year_matches = re.findall(r"\b(20\d{2})\b", sql)
    if not year_matches:
        return None, None

    original_year = int(year_matches[0])

    for candidate_year in FALLBACK_YEARS:
        if candidate_year == original_year:
            continue  # já foi testado

        new_sql = sql.replace(str(original_year), str(candidate_year))
        new_question = question.replace(str(original_year), str(candidate_year))
        
        # Substitui também "ano passado" se o ano for relativo
        if run_and_check(config, new_sql, gold_path):
            print(f"    → Redefinido: {original_year} → {candidate_year}")
            return new_question, new_sql

    return None, None


def main():
    parser = argparse.ArgumentParser(description="Gera benchmark_tasks.jsonl baseado em planilha Excel.")
    parser.add_argument("--limit", type=str, default="all", help="Número de perguntas a gerar (int ou 'all').")
    args = parser.parse_args()

    config = load_json("config.json")
    excel_path = ROOT / "material" / "perguntas.xlsx"
    output_path = ROOT / "tasks" / "benchmark_tasks.jsonl"
    gold_dir = ROOT / "gold"
    gold_dir.mkdir(parents=True, exist_ok=True)

    if not excel_path.exists():
        print(f"Erro: Planilha não encontrada em {excel_path}")
        sys.exit(1)

    print(f"Lendo planilha: {excel_path}")
    xls = pd.ExcelFile(excel_path)

    all_rows = []
    for sheet_name in xls.sheet_names:
        df_sheet = pd.read_excel(xls, sheet_name=sheet_name)
        if "PERGUNTA SIMPLIFICADA" in df_sheet.columns and "COMANDO SQL" in df_sheet.columns:
            df_cleaned = df_sheet[["PERGUNTA SIMPLIFICADA", "COMANDO SQL"]].dropna()
            all_rows.extend(df_cleaned.to_dict("records"))

    print(f"Total de linhas encontradas em todas as abas: {len(all_rows)}")

    limit = len(all_rows) if args.limit.lower() == "all" else int(args.limit)
    print(f"Iniciando geração de {limit} tarefas com validação SQL e verificação de resultados...\n")

    tasks = []
    count = 0

    for row in all_rows:
        if count >= limit:
            break

        question = str(row["PERGUNTA SIMPLIFICADA"])
        sql = str(row["COMANDO SQL"])
        task_id = f"pg_{count + 1:03d}"
        gold_path = str(gold_dir / f"{task_id}.csv")

        # 1. Tenta o SQL original
        if run_and_check(config, sql, gold_path):
            status = "✓"
        else:
            # 2. SQL falhou ou retornou vazio — tenta redefinição por ano
            new_question, new_sql = redefine_question(question, sql, config, gold_path)
            if new_question:
                question, sql = new_question, new_sql
                status = "↺ redefinido"
            else:
                print(f"[SKIP] Sem dados para: {question[:80]}")
                continue

        tasks.append({
            "task_id": task_id,
            "question": question,
            "gold_sql": sql,
            "gold_result_path": f"gold/{task_id}.csv",
        })
        count += 1
        print(f"[{count:3d}/{limit}] {task_id}  {status}")

    # Salva o resultado
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        for t in tasks:
            f.write(json.dumps(t, ensure_ascii=False) + "\n")

    print(f"\nSucesso! {len(tasks)} tarefas geradas em {output_path}")


if __name__ == "__main__":
    main()
