#!/usr/bin/env python3
import json
import os


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TASKS_PATH = os.path.join(PROJECT_ROOT, "tasks", "tasks.jsonl")

FARM_NAME = "Parousia"
LOTS = ["Lote A", "Lote B", "Lote C", "Lote D", "Lote E", "Lote N"]
SOURCE_SNAPSHOT = "postgres_local_v1"
DEFAULT_LITE_DOCS = [
    "context/schema_reference.md",
    "context/kpi_dictionary.md",
    "context/prompt_contract.md",
]


def make_task(
    task_id,
    question,
    sql_text,
    tables,
    tags,
    difficulty,
    required_columns=None,
    ignore_order=False,
    allow_header_mismatch=True,
):
    return {
        "task_id": task_id,
        "mode": "lite",
        "question": question,
        "source_snapshot": SOURCE_SNAPSHOT,
        "schemas": ["public"],
        "tables": tables,
        "docs": DEFAULT_LITE_DOCS,
        "gold_sql": sql_text,
        "gold_result_path": f"gold/{task_id}.csv",
        "difficulty": difficulty,
        "comparison_params": {
            "ignore_order": ignore_order,
            "condition_columns": [],
            "required_columns": required_columns or [],
            "allow_header_mismatch": allow_header_mismatch,
        },
        "tags": tags,
    }


def latest_value_sql(lote_name, kpi_name):
    return (
        "SELECT l.name AS lote_name, m.date_record, ROUND(m.value::numeric, 4) AS value "
        "FROM public.measure m "
        "JOIN public.lote l ON l.id = m.lote_id "
        "JOIN public.kpi k ON k.id = m.id_kpi_mea "
        f"WHERE l.name = '{lote_name}' AND k.name_kpi = '{kpi_name}' "
        "ORDER BY m.date_record DESC LIMIT 1;"
    )


def latest_delta_sql(lote_name, kpi_name):
    return (
        "WITH prev_values AS ("
        "SELECT m.date_record, m.value, "
        "LAG(m.date_record) OVER (ORDER BY m.date_record ASC) AS previous_date, "
        "LAG(m.value) OVER (ORDER BY m.date_record ASC) AS previous_value "
        "FROM public.measure m "
        "JOIN public.lote l ON l.id = m.lote_id "
        "JOIN public.kpi k ON k.id = m.id_kpi_mea "
        f"WHERE l.name = '{lote_name}' AND k.name_kpi = '{kpi_name}'"
        ") "
        "SELECT date_record AS current_date, value AS current_value, "
        "previous_date, previous_value, "
        "ROUND((value - previous_value)::numeric, 4) AS delta_value "
        "FROM prev_values "
        "ORDER BY date_record DESC LIMIT 1;"
    )


def lot_kpi_aggregate_sql(lote_name, kpi_name, agg_fn, alias):
    return (
        f"SELECT ROUND({agg_fn}(m.value)::numeric, 4) AS {alias} "
        "FROM public.measure m "
        "JOIN public.lote l ON l.id = m.lote_id "
        "JOIN public.kpi k ON k.id = m.id_kpi_mea "
        f"WHERE l.name = '{lote_name}' AND k.name_kpi = '{kpi_name}';"
    )


def ranking_sql(kpi_name, order_keyword, limit_value):
    return (
        "SELECT l.name AS lote_name, ROUND(AVG(m.value)::numeric, 4) AS avg_value "
        "FROM public.measure m "
        "JOIN public.lote l ON l.id = m.lote_id "
        "JOIN public.kpi k ON k.id = m.id_kpi_mea "
        f"WHERE k.name_kpi = '{kpi_name}' "
        f"GROUP BY l.name ORDER BY avg_value {order_keyword}, l.name LIMIT {limit_value};"
    )


def month_metric_sql(kpi_name, label, agg_fn, start_date, end_date, period_label):
    return (
        f"SELECT ROUND({agg_fn}(m.value)::numeric, 4) AS metric_value "
        "FROM public.measure m "
        "JOIN public.kpi k ON k.id = m.id_kpi_mea "
        f"WHERE k.name_kpi = '{kpi_name}' "
        f"AND m.date_record >= DATE '{start_date}' AND m.date_record < DATE '{end_date}';"
    )


def month_compare_sql(kpi_name, agg_fn, alias):
    return (
        f"SELECT {alias} FROM ("
        "SELECT "
        f"ROUND({agg_fn}(CASE WHEN m.date_record >= DATE '2026-01-01' AND m.date_record < DATE '2026-02-01' THEN m.value END)::numeric, 4) AS jan_metric_value, "
        f"ROUND({agg_fn}(CASE WHEN m.date_record >= DATE '2026-02-01' AND m.date_record < DATE '2026-03-01' THEN m.value END)::numeric, 4) AS feb_metric_value "
        "FROM public.measure m "
        "JOIN public.kpi k ON k.id = m.id_kpi_mea "
        f"WHERE k.name_kpi = '{kpi_name}'"
        ") sub;"
    )


def generate_metadata_tasks():
    tasks = []
    tasks.append(
        make_task(
            "pg_001",
            "Liste as tabelas disponíveis no schema public e a quantidade de colunas de cada uma.",
            "SELECT table_name, COUNT(*) AS column_count FROM information_schema.columns WHERE table_schema = 'public' GROUP BY table_name ORDER BY table_name;",
            ["information_schema.columns"],
            ["schema", "metadata"],
            "easy",
            ignore_order=True,
        )
    )
    tasks.append(
        make_task(
            "pg_002",
            "Mostre a quantidade de registros existente em cada tabela principal do banco.",
            "SELECT 'dado_complementar' AS table_name, COUNT(*) AS row_count FROM public.dado_complementar UNION ALL "
            "SELECT 'farm', COUNT(*) FROM public.farm UNION ALL "
            "SELECT 'kpi', COUNT(*) FROM public.kpi UNION ALL "
            "SELECT 'lote', COUNT(*) FROM public.lote UNION ALL "
            "SELECT 'measure', COUNT(*) FROM public.measure ORDER BY table_name;",
            ["farm", "kpi", "lote", "measure", "dado_complementar"],
            ["count", "metadata"],
            "easy",
            ignore_order=True,
        )
    )
    tasks.append(
        make_task(
            "pg_003",
            "Liste todas as KPIs disponíveis no banco com id, nome e tipo.",
            "SELECT id AS kpi_id, name_kpi, type_kpi FROM public.kpi ORDER BY id;",
            ["kpi"],
            ["kpi", "metadata"],
            "easy",
        )
    )
    tasks.append(
        make_task(
            "pg_004",
            "Quantas KPIs estão cadastradas na tabela kpi?",
            "SELECT COUNT(*) AS kpi_count FROM public.kpi;",
            ["kpi"],
            ["kpi", "count"],
            "easy",
        )
    )
    tasks.append(
        make_task(
            "pg_005",
            "Qual é o período coberto pelas medições da tabela measure? Retorne a primeira data, a última data e a quantidade de datas distintas.",
            "SELECT MIN(date_record) AS first_date, MAX(date_record) AS last_date, COUNT(DISTINCT date_record) AS distinct_dates FROM public.measure;",
            ["measure"],
            ["measure", "date"],
            "easy",
        )
    )
    tasks.append(
        make_task(
            "pg_006",
            "Qual é o período coberto pelos dados complementares? Retorne a primeira referência, a última referência e a quantidade de datas distintas.",
            "SELECT MIN(data_ref) AS first_ref, MAX(data_ref) AS last_ref, COUNT(DISTINCT data_ref) AS distinct_refs FROM public.dado_complementar;",
            ["dado_complementar"],
            ["dado_complementar", "date"],
            "easy",
        )
    )
    tasks.append(
        make_task(
            "pg_007",
            "Quantos lotes existem no cadastro e quantos lotes possuem medições registradas?",
            "SELECT (SELECT COUNT(*) FROM public.lote) AS total_lotes_cadastrados, "
            "(SELECT COUNT(DISTINCT lote_id) FROM public.measure) AS lotes_com_medicoes;",
            ["lote", "measure"],
            ["lote", "measure", "count"],
            "easy",
        )
    )
    tasks.append(
        make_task(
            "pg_008",
            "Para cada lote que possui medições, informe o nome do lote, a quantidade de medições, a primeira data registrada e a última data registrada.",
            "SELECT l.name AS lote_name, COUNT(*) AS measure_count, MIN(m.date_record) AS first_date, MAX(m.date_record) AS last_date "
            "FROM public.measure m JOIN public.lote l ON l.id = m.lote_id "
            "GROUP BY l.name ORDER BY l.name;",
            ["lote", "measure"],
            ["join", "aggregation", "date"],
            "easy",
            ignore_order=True,
        )
    )
    tasks.append(
        make_task(
            "pg_009",
            "Quais KPIs possuem medições e quantos registros existem para cada uma delas?",
            "SELECT k.id AS kpi_id, k.name_kpi, COUNT(m.*) AS measure_count "
            "FROM public.kpi k JOIN public.measure m ON m.id_kpi_mea = k.id "
            "GROUP BY k.id, k.name_kpi ORDER BY k.id;",
            ["kpi", "measure"],
            ["kpi", "measure", "count"],
            "easy",
        )
    )
    tasks.append(
        make_task(
            "pg_010",
            "Na data mais recente da tabela measure, quantas medições existem por lote?",
            "WITH latest AS (SELECT lote_id, id_kpi_mea, MAX(date_record) AS max_date FROM public.measure GROUP BY lote_id, id_kpi_mea) "
            "SELECT l.name AS lote_name, COUNT(*) AS measure_count "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            "JOIN latest x ON m.date_record = x.max_date "
            "GROUP BY l.name ORDER BY l.name;",
            ["measure", "lote"],
            ["measure", "date", "count"],
            "easy",
        )
    )
    return tasks


def generate_latest_tasks(start_idx):
    specs = [
        ("Lote A", "Producao", "produção"),
        ("Lote A", "DEL", "DEL"),
        ("Lote B", "Consumo", "consumo"),
        ("Lote B", "Feed Cost", "Feed Cost"),
        ("Lote C", "fat", "gordura"),
        ("Lote C", "pro", "proteína"),
        ("Lote D", "vaca_mastite", "mastite"),
        ("Lote D", "Animais", "animais"),
        ("Lote E", "Sobras", "sobras"),
        ("Lote N", "Media_Producao", "média de produção"),
    ]
    tasks = []
    idx = start_idx
    for lote_name, kpi_name, label in specs:
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                f"Mostre o nome do lote, a data de registro e o valor mais recente de {label} do {lote_name} da fazenda {FARM_NAME}.",
                latest_value_sql(lote_name, kpi_name),
                ["measure", "farm", "lote", "kpi"],
                ["latest", "lote", "kpi"],
                "easy",
            )
        )
        idx += 1
    return tasks


def generate_latest_delta_tasks(start_idx):
    specs = [
        ("Lote A", "Producao", "produção"),
        ("Lote A", "DEL", "DEL"),
        ("Lote B", "Consumo", "consumo"),
        ("Lote B", "Feed Cost", "Feed Cost"),
        ("Lote C", "fat", "gordura"),
        ("Lote C", "pro", "proteína"),
        ("Lote D", "vaca_mastite", "mastite"),
        ("Lote D", "Animais", "animais"),
        ("Lote E", "Sobras", "sobras"),
        ("Lote N", "Media_Producao", "média de produção"),
    ]
    tasks = []
    idx = start_idx
    for lote_name, kpi_name, label in specs:
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                f"Compare o valor mais recente com o valor imediatamente anterior de {label} do {lote_name} da fazenda {FARM_NAME}, retornando a data atual, o valor atual, a data anterior, o valor anterior e a variação absoluta (nesta ordem).",
                latest_delta_sql(lote_name, kpi_name),
                ["measure", "farm", "lote", "kpi"],
                ["latest", "comparison", "window", "kpi"],
                "medium",
            )
        )
        idx += 1
    return tasks


def generate_aggregate_tasks(start_idx):
    specs = [
        ("AVG", "avg_value", "Qual é a média histórica de produção do Lote A da fazenda Parousia?", "Lote A", "Producao", "produção"),
        ("AVG", "avg_value", "Qual é a média histórica de consumo do Lote C da fazenda Parousia?", "Lote C", "Consumo", "consumo"),
        ("AVG", "avg_value", "Qual é a média histórica de Feed Cost do Lote E da fazenda Parousia?", "Lote E", "Feed Cost", "Feed Cost"),
        ("AVG", "avg_value", "Qual é a média histórica de DEL do Lote N da fazenda Parousia?", "Lote N", "DEL", "DEL"),
        ("SUM", "total_value", "Qual é o total acumulado de produção do Lote B da fazenda Parousia?", "Lote B", "Producao", "produção"),
        ("SUM", "total_value", "Qual é o total acumulado de consumo do Lote D da fazenda Parousia?", "Lote D", "Consumo", "consumo"),
        ("SUM", "total_value", "Qual é o total acumulado de Feed Cost do Lote A da fazenda Parousia?", "Lote A", "Feed Cost", "Feed Cost"),
        ("SUM", "total_value", "Qual é o total acumulado de Sobras do Lote E da fazenda Parousia?", "Lote E", "Sobras", "Sobras"),
        ("MIN", "min_value", "Qual foi o menor valor histórico de gordura no Lote A da fazenda Parousia?", "Lote A", "fat", "gordura"),
        ("MIN", "min_value", "Qual foi o menor valor histórico de proteína no Lote C da fazenda Parousia?", "Lote C", "pro", "proteína"),
        ("MIN", "min_value", "Qual foi o menor valor histórico de vaca_mastite no Lote D da fazenda Parousia?", "Lote D", "vaca_mastite", "mastite"),
        ("MIN", "min_value", "Qual foi o menor valor histórico de DEL no Lote N da fazenda Parousia?", "Lote N", "DEL", "DEL"),
        ("MAX", "max_value", "Qual foi o maior valor histórico de produção no Lote C da fazenda Parousia?", "Lote C", "Producao", "produção"),
        ("MAX", "max_value", "Qual foi o maior valor histórico de consumo no Lote B da fazenda Parousia?", "Lote B", "Consumo", "consumo"),
        ("MAX", "max_value", "Qual foi o maior valor histórico de Feed Cost no Lote D da fazenda Parousia?", "Lote D", "Feed Cost", "Feed Cost"),
        ("MAX", "max_value", "Qual foi o maior valor histórico de Sobras no Lote N da fazenda Parousia?", "Lote N", "Sobras", "Sobras"),
    ]
    tasks = []
    idx = start_idx
    for agg_fn, alias, question, lote_name, kpi_name, _label in specs:
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                question,
                lot_kpi_aggregate_sql(lote_name, kpi_name, agg_fn, alias),
                ["measure", "farm", "lote", "kpi"],
                ["aggregation", "lote", "kpi", agg_fn.lower()],
                "easy" if agg_fn in {"AVG", "SUM"} else "medium",
            )
        )
        idx += 1
    return tasks


def generate_ranking_tasks(start_idx):
    specs = [
        ("Producao", "produção"),
        ("Consumo", "consumo"),
        ("Feed Cost", "Feed Cost"),
        ("DEL", "DEL"),
    ]
    tasks = []
    idx = start_idx
    for kpi_name, label in specs:
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                f"Qual lote da fazenda {FARM_NAME} tem a maior média de {label} considerando todo o período disponível? Em caso de empate, ordene pelo nome do lote.",
                ranking_sql(kpi_name, "DESC", 1),
                ["measure", "farm", "lote", "kpi"],
                ["ranking", "top1", "kpi"],
                "medium",
            )
        )
        idx += 1
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                f"Qual lote da fazenda {FARM_NAME} tem a menor média de {label} considerando todo o período disponível? Em caso de empate, ordene pelo nome do lote.",
                ranking_sql(kpi_name, "ASC", 1),
                ["measure", "farm", "lote", "kpi"],
                ["ranking", "bottom1", "kpi"],
                "medium",
            )
        )
        idx += 1
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                f"Mostre os 3 lotes da fazenda {FARM_NAME} com as maiores médias de {label}, junto com suas respectivas médias. Em caso de empate, ordene pelo nome do lote.",
                ranking_sql(kpi_name, "DESC", 3),
                ["measure", "farm", "lote", "kpi"],
                ["ranking", "top3", "kpi"],
                "medium",
            )
        )
        idx += 1
    return tasks


def generate_month_tasks(start_idx):
    specs = [
        ("Producao", "produção total", "SUM"),
        ("Consumo", "consumo total", "SUM"),
        ("Feed Cost", "Feed Cost total", "SUM"),
        ("DEL", "DEL médio", "AVG"),
        ("fat", "gordura média", "AVG"),
        ("pro", "proteína média", "AVG"),
    ]
    months = [
        ("2026-01-01", "2026-02-01", "janeiro de 2026"),
        ("2026-02-01", "2026-03-01", "fevereiro de 2026"),
    ]
    tasks = []
    idx = start_idx
    for kpi_name, label, agg_fn in specs:
        for start_date, end_date, period_label in months:
            tasks.append(
                make_task(
                    f"pg_{idx:03d}",
                    f"Qual foi {label} da fazenda {FARM_NAME} em {period_label}?",
                    month_metric_sql(kpi_name, label, agg_fn, start_date, end_date, period_label),
                    ["measure", "farm", "kpi"],
                    ["month", agg_fn.lower(), "farm"],
                    "easy",
                )
            )
            idx += 1
    return tasks


def generate_month_compare_tasks(start_idx):
    specs = [
        ("Producao", "SUM", "ROUND((feb_metric_value - jan_metric_value)::numeric, 4) AS delta_value", "Qual foi a variação absoluta entre fevereiro e janeiro de 2026 na produção total da fazenda Parousia?"),
        ("Consumo", "SUM", "ROUND((feb_metric_value - jan_metric_value)::numeric, 4) AS delta_value", "Qual foi a variação absoluta entre fevereiro e janeiro de 2026 no consumo total da fazenda Parousia?"),
        ("Feed Cost", "SUM", "ROUND((feb_metric_value - jan_metric_value)::numeric, 4) AS delta_value", "Qual foi a variação absoluta entre fevereiro e janeiro de 2026 no Feed Cost total da fazenda Parousia?"),
        ("DEL", "AVG", "ROUND((feb_metric_value - jan_metric_value)::numeric, 4) AS delta_value", "Qual foi a variação absoluta entre fevereiro e janeiro de 2026 no DEL médio da fazenda Parousia?"),
        ("Producao", "SUM", "CASE WHEN jan_metric_value = 0 THEN NULL ELSE ROUND((((feb_metric_value - jan_metric_value) / NULLIF(jan_metric_value, 0)) * 100)::numeric, 4) END AS pct_change", "Qual foi a variação percentual entre fevereiro e janeiro de 2026 na produção total da fazenda Parousia?"),
        ("Consumo", "SUM", "CASE WHEN jan_metric_value = 0 THEN NULL ELSE ROUND((((feb_metric_value - jan_metric_value) / NULLIF(jan_metric_value, 0)) * 100)::numeric, 4) END AS pct_change", "Qual foi a variação percentual entre fevereiro e janeiro de 2026 no consumo total da fazenda Parousia?"),
        ("Feed Cost", "SUM", "CASE WHEN jan_metric_value = 0 THEN NULL ELSE ROUND((((feb_metric_value - jan_metric_value) / NULLIF(jan_metric_value, 0)) * 100)::numeric, 4) END AS pct_change", "Qual foi a variação percentual entre fevereiro e janeiro de 2026 no Feed Cost total da fazenda Parousia?"),
        ("DEL", "AVG", "CASE WHEN jan_metric_value = 0 THEN NULL ELSE ROUND((((feb_metric_value - jan_metric_value) / NULLIF(jan_metric_value, 0)) * 100)::numeric, 4) END AS pct_change", "Qual foi a variação percentual entre fevereiro e janeiro de 2026 no DEL médio da fazenda Parousia?"),
    ]
    tasks = []
    idx = start_idx
    for kpi_name, agg_fn, alias_sql, question in specs:
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                question,
                month_compare_sql(kpi_name, agg_fn, alias_sql),
                ["measure", "farm", "kpi"],
                ["month", "comparison", agg_fn.lower()],
                "medium",
            )
        )
        idx += 1
    return tasks


def generate_latest_date_summary_tasks(start_idx):
    tasks = []
    idx = start_idx
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Na data mais recente da tabela measure, mostre a produção por lote.",
            "WITH latest AS (SELECT lote_id, id_kpi_mea, MAX(date_record) AS max_date FROM public.measure GROUP BY lote_id, id_kpi_mea) "
            "SELECT l.name AS lote_name, ROUND(m.value::numeric, 4) AS production_value "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "JOIN latest x ON x.lote_id = m.lote_id AND x.id_kpi_mea = m.id_kpi_mea AND x.max_date = m.date_record "
            "WHERE k.name_kpi = 'Producao' "
            "ORDER BY l.name;",
            ["measure", "farm", "lote", "kpi"],
            ["latest", "timeseries", "kpi"],
            "medium",
        )
    )
    idx += 1
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Na data mais recente da tabela measure, mostre o DEL por lote.",
            "WITH latest AS (SELECT lote_id, id_kpi_mea, MAX(date_record) AS max_date FROM public.measure GROUP BY lote_id, id_kpi_mea) "
            "SELECT l.name AS lote_name, ROUND(m.value::numeric, 4) AS del_value "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "JOIN latest x ON x.lote_id = m.lote_id AND x.id_kpi_mea = m.id_kpi_mea AND x.max_date = m.date_record "
            "WHERE k.name_kpi = 'DEL' "
            "ORDER BY l.name;",
            ["measure", "farm", "lote", "kpi"],
            ["latest", "timeseries", "kpi"],
            "medium",
        )
    )
    idx += 1
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Na data mais recente da tabela measure, qual lote tem o maior Feed Cost?",
            "WITH latest AS (SELECT lote_id, id_kpi_mea, MAX(date_record) AS max_date FROM public.measure GROUP BY lote_id, id_kpi_mea) "
            "SELECT l.name AS lote_name, ROUND(m.value::numeric, 4) AS feed_cost_value "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "JOIN latest x ON x.lote_id = m.lote_id AND x.id_kpi_mea = m.id_kpi_mea AND x.max_date = m.date_record "
            "WHERE k.name_kpi = 'Feed Cost' "
            "ORDER BY feed_cost_value DESC, l.name LIMIT 1;",
            ["measure", "farm", "lote", "kpi"],
            ["latest", "ranking", "kpi"],
            "medium",
        )
    )
    idx += 1
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Na data mais recente da tabela measure, qual lote tem a menor gordura?",
            "WITH latest AS (SELECT lote_id, id_kpi_mea, MAX(date_record) AS max_date FROM public.measure GROUP BY lote_id, id_kpi_mea) "
            "SELECT l.name AS lote_name, ROUND(m.value::numeric, 4) AS fat_value "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "JOIN latest x ON x.lote_id = m.lote_id AND x.id_kpi_mea = m.id_kpi_mea AND x.max_date = m.date_record "
            "WHERE k.name_kpi = 'fat' "
            "ORDER BY fat_value ASC, l.name LIMIT 1;",
            ["measure", "farm", "lote", "kpi"],
            ["latest", "ranking", "kpi"],
            "medium",
        )
    )
    idx += 1
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Na data mais recente da tabela measure, quais lotes têm valor positivo de vaca_mastite?",
            "WITH latest AS (SELECT lote_id, id_kpi_mea, MAX(date_record) AS max_date FROM public.measure GROUP BY lote_id, id_kpi_mea) "
            "SELECT l.name AS lote_name, ROUND(m.value::numeric, 4) AS mastite_value "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "JOIN latest x ON x.lote_id = m.lote_id AND x.id_kpi_mea = m.id_kpi_mea AND x.max_date = m.date_record "
            "WHERE k.name_kpi = 'vaca_mastite' AND m.value > 0 "
            "ORDER BY mastite_value DESC, l.name;",
            ["measure", "farm", "lote", "kpi"],
            ["latest", "filter", "kpi"],
            "medium",
        )
    )
    idx += 1
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Na data mais recente da tabela measure, quantas KPIs distintas estão presentes por lote?",
            "WITH latest AS (SELECT lote_id, id_kpi_mea, MAX(date_record) AS max_date FROM public.measure GROUP BY lote_id, id_kpi_mea) "
            "SELECT l.name AS lote_name, COUNT(DISTINCT m.id_kpi_mea) AS kpi_count "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            "JOIN latest x ON x.lote_id = m.lote_id AND x.id_kpi_mea = m.id_kpi_mea AND x.max_date = m.date_record "
            "GROUP BY l.name ORDER BY l.name;",
            ["measure", "lote"],
            ["latest", "count", "kpi"],
            "medium",
        )
    )
    return tasks


def generate_dado_tasks(start_idx):
    specs = [
        (
            "Para a data mais recente de dado_complementar, retorne cada atributo e o respectivo valor.",
            "WITH latest AS (SELECT atributo, MAX(data_ref) AS max_date FROM public.dado_complementar GROUP BY atributo) "
            "SELECT d.atributo, d.value FROM public.dado_complementar d "
            "JOIN latest l ON d.atributo = l.atributo AND d.data_ref = l.max_date ORDER BY d.atributo;",
            ["dado_complementar", "latest"],
            "easy",
        ),
        (
            "Mostre a evolução mensal do atributo preco na tabela dado_complementar, ordenada por data de referência.",
            "SELECT data_ref, value FROM public.dado_complementar WHERE atributo = 'preco' ORDER BY data_ref;",
            ["dado_complementar", "preco", "timeseries"],
            "easy",
        ),
        (
            "Qual é a média histórica do atributo preco na tabela dado_complementar?",
            "SELECT ROUND(AVG(value)::numeric, 4) AS avg_preco FROM public.dado_complementar WHERE atributo = 'preco';",
            ["dado_complementar", "preco", "average"],
            "easy",
        ),
        (
            "Na data mais recente de dado_complementar, quais são os valores de gordura, proteina, ccs, cbt e preco?",
            "WITH latest AS (SELECT atributo, MAX(data_ref) AS max_date FROM public.dado_complementar GROUP BY atributo) "
            "SELECT d.atributo, d.value FROM public.dado_complementar d "
            "JOIN latest l ON d.atributo = l.atributo AND d.data_ref = l.max_date "
            "WHERE d.atributo IN ('gordura','proteina','ccs','cbt','preco') ORDER BY d.atributo;",
            ["dado_complementar", "latest", "selected-attrs"],
            "easy",
        ),
        (
            "Em qual data ocorreu o maior valor de ccs na tabela dado_complementar e qual foi esse valor? Em caso de empate no valor, retorne a data mais recente.",
            "SELECT data_ref, value FROM public.dado_complementar WHERE atributo = 'ccs' ORDER BY value DESC, data_ref DESC LIMIT 1;",
            ["dado_complementar", "ccs", "max"],
            "medium",
        ),
        (
            "Em qual data ocorreu o menor valor de cbt na tabela dado_complementar e qual foi esse valor? Em caso de empate no valor, retorne a data mais recente.",
            "SELECT data_ref, value FROM public.dado_complementar WHERE atributo = 'cbt' ORDER BY value ASC, data_ref DESC LIMIT 1;",
            ["dado_complementar", "cbt", "min"],
            "medium",
        ),
        (
            "Compare o valor mais recente com o valor da referência anterior para os atributos preco, gordura e proteina, retornando também a diferença.",
            "WITH ranked AS ("
            "SELECT atributo, data_ref, value, ROW_NUMBER() OVER (PARTITION BY atributo ORDER BY data_ref DESC) AS rn "
            "FROM public.dado_complementar WHERE atributo IN ('preco','gordura','proteina')"
            ") "
            "SELECT cur.atributo, cur.data_ref AS current_ref, cur.value AS current_value, "
            "prev.data_ref AS previous_ref, prev.value AS previous_value, "
            "ROUND((cur.value - prev.value)::numeric, 4) AS delta_value "
            "FROM ranked cur JOIN ranked prev ON prev.atributo = cur.atributo AND prev.rn = 2 "
            "WHERE cur.rn = 1 ORDER BY cur.atributo;",
            ["dado_complementar", "comparison", "window"],
            "medium",
        ),
        (
            "Qual é a média anual do atributo preco na tabela dado_complementar?",
            "SELECT EXTRACT(YEAR FROM data_ref)::int AS ref_year, ROUND(AVG(value)::numeric, 4) AS avg_value "
            "FROM public.dado_complementar WHERE atributo = 'preco' "
            "GROUP BY EXTRACT(YEAR FROM data_ref)::int ORDER BY ref_year;",
            ["dado_complementar", "preco", "aggregation"],
            "medium",
        ),
        (
            "Na data mais recente de dado_complementar, quantos atributos distintos estão presentes?",
            "WITH latest AS (SELECT atributo, MAX(data_ref) AS max_date FROM public.dado_complementar GROUP BY atributo) "
            "SELECT COUNT(DISTINCT d.atributo) AS attribute_count "
            "FROM public.dado_complementar d JOIN latest l ON d.atributo = l.atributo AND d.data_ref = l.max_date;",
            ["dado_complementar", "count", "latest"],
            "easy",
        ),
        (
            "Para o atributo preco, retorne a primeira referência, o primeiro valor, a última referência, o último valor e a diferença entre eles.",
            "WITH ordered AS ("
            "SELECT data_ref, value, ROW_NUMBER() OVER (ORDER BY data_ref ASC) AS rn_first, "
            "ROW_NUMBER() OVER (ORDER BY data_ref DESC) AS rn_last "
            "FROM public.dado_complementar WHERE atributo = 'preco'"
            ") "
            "SELECT first_row.data_ref AS first_ref, first_row.value AS first_value, "
            "last_row.data_ref AS last_ref, last_row.value AS last_value, "
            "ROUND((last_row.value - first_row.value)::numeric, 4) AS delta_value "
            "FROM ordered first_row JOIN ordered last_row ON first_row.rn_first = 1 AND last_row.rn_last = 1;",
            ["dado_complementar", "comparison", "window"],
            "medium",
        ),
    ]
    tasks = []
    idx = start_idx
    for question, sql_text, tags, difficulty in specs:
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                question,
                sql_text,
                ["dado_complementar"],
                tags,
                difficulty,
            )
        )
        idx += 1
    return tasks


def generate_advanced_tasks(start_idx):
    tasks = []
    idx = start_idx
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Qual lote da fazenda Parousia tem a maior razão média entre produção e consumo considerando as datas em que ambas as KPIs existem?",
            "WITH prod AS ("
            "SELECT lote_id, date_record, value AS production_value "
            "FROM public.measure m JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "WHERE k.name_kpi = 'Producao'"
            "), cons AS ("
            "SELECT lote_id, date_record, value AS consumption_value "
            "FROM public.measure m JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "WHERE k.name_kpi = 'Consumo'"
            "), paired AS ("
            "SELECT p.lote_id, p.date_record, p.production_value, c.consumption_value "
            "FROM prod p JOIN cons c "
            "ON c.lote_id = p.lote_id AND c.date_record = p.date_record"
            ") "
            "SELECT l.name AS lote_name, ROUND(AVG(paired.production_value / NULLIF(paired.consumption_value, 0))::numeric, 4) AS avg_ratio "
            "FROM paired "
            "JOIN public.lote l ON l.id = paired.lote_id "
            "GROUP BY l.name ORDER BY avg_ratio DESC, l.name LIMIT 1;",
            ["measure", "farm", "lote", "kpi"],
            ["advanced", "ratio", "ranking"],
            "hard",
        )
    )
    idx += 1
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Qual lote da fazenda Parousia tem a menor razão média entre Feed Cost e produção considerando as datas em que ambas as KPIs existem?",
            "WITH feed_cost AS ("
            "SELECT lote_id, date_record, value AS feed_cost_value "
            "FROM public.measure m JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "WHERE k.name_kpi = 'Feed Cost'"
            "), prod AS ("
            "SELECT lote_id, date_record, value AS production_value "
            "FROM public.measure m JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "WHERE k.name_kpi = 'Producao'"
            "), paired AS ("
            "SELECT fc.lote_id, fc.date_record, fc.feed_cost_value, p.production_value "
            "FROM feed_cost fc JOIN prod p "
            "ON p.lote_id = fc.lote_id AND p.date_record = fc.date_record"
            ") "
            "SELECT l.name AS lote_name, ROUND(AVG(paired.feed_cost_value / NULLIF(paired.production_value, 0))::numeric, 4) AS avg_ratio "
            "FROM paired "
            "JOIN public.lote l ON l.id = paired.lote_id "
            "GROUP BY l.name ORDER BY avg_ratio ASC, l.name LIMIT 1;",
            ["measure", "farm", "lote", "kpi"],
            ["advanced", "ratio", "ranking"],
            "hard",
        )
    )
    idx += 1
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Na data mais recente da tabela measure, retorne por lote a produção, o Feed Cost e a razão Feed Cost dividido pela produção.",
            "WITH latest AS (SELECT lote_id, id_kpi_mea, MAX(date_record) AS max_date FROM public.measure GROUP BY lote_id, id_kpi_mea), "
            "prod AS ("
            "SELECT m.lote_id, m.date_record, m.value AS production_value "
            "FROM public.measure m JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "JOIN latest x ON x.lote_id = m.lote_id AND x.id_kpi_mea = m.id_kpi_mea AND x.max_date = m.date_record "
            "WHERE k.name_kpi = 'Producao'"
            "), feed_cost AS ("
            "SELECT m.lote_id, m.date_record, m.value AS feed_cost_value "
            "FROM public.measure m JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "JOIN latest x ON x.lote_id = m.lote_id AND x.id_kpi_mea = m.id_kpi_mea AND x.max_date = m.date_record "
            "WHERE k.name_kpi = 'Feed Cost'"
            ") "
            "SELECT l.name AS lote_name, ROUND(prod.production_value::numeric, 4) AS production_value, "
            "ROUND(feed_cost.feed_cost_value::numeric, 4) AS feed_cost_value, "
            "ROUND((feed_cost.feed_cost_value / NULLIF(prod.production_value, 0))::numeric, 4) AS feed_cost_ratio "
            "FROM prod JOIN feed_cost ON feed_cost.lote_id = prod.lote_id "
            "JOIN public.lote l ON l.id = prod.lote_id "
            "ORDER BY l.name;",
            ["measure", "lote", "kpi"],
            ["advanced", "latest", "ratio"],
            "hard",
        )
    )
    idx += 1
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Qual foi a variação de produção entre fevereiro e janeiro de 2026 por lote na fazenda Parousia?",
            "WITH monthly AS ("
            "SELECT l.name AS lote_name, DATE_TRUNC('month', m.date_record)::date AS month_start, "
            "ROUND(SUM(m.value)::numeric, 4) AS total_value "
            "FROM public.measure m "
            "JOIN public.lote l ON l.id = m.lote_id "
            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "WHERE k.name_kpi = 'Producao' "
            "AND m.date_record >= DATE '2026-01-01' AND m.date_record < DATE '2026-03-01' "
            "GROUP BY l.name, DATE_TRUNC('month', m.date_record)::date"
            ") "
            "SELECT jan.lote_name, jan.total_value AS january_value, feb.total_value AS february_value, "
            "ROUND((feb.total_value - jan.total_value)::numeric, 4) AS delta_value "
            "FROM monthly jan JOIN monthly feb "
            "ON feb.lote_name = jan.lote_name "
            "WHERE jan.month_start = DATE '2026-01-01' AND feb.month_start = DATE '2026-02-01' "
            "ORDER BY jan.lote_name;",
            ["measure", "farm", "lote", "kpi"],
            ["advanced", "month", "comparison"],
            "hard",
        )
    )
    idx += 1
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Qual lote da fazenda Parousia tem a maior razão média entre gordura e proteína considerando as datas em que ambas as KPIs existem?",
            "WITH fat_values AS ("
            "SELECT lote_id, date_record, value AS fat_value "
            "FROM public.measure m JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "WHERE k.name_kpi = 'fat'"
            "), pro_values AS ("
            "SELECT lote_id, date_record, value AS pro_value "
            "FROM public.measure m JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "WHERE k.name_kpi = 'pro'"
            "), paired AS ("
            "SELECT f.lote_id, f.date_record, f.fat_value, p.pro_value "
            "FROM fat_values f JOIN pro_values p "
            "ON p.lote_id = f.lote_id AND p.date_record = f.date_record"
            ") "
            "SELECT l.name AS lote_name, ROUND(AVG(paired.fat_value / NULLIF(paired.pro_value, 0))::numeric, 4) AS avg_ratio "
            "FROM paired "
            "JOIN public.lote l ON l.id = paired.lote_id "
            "GROUP BY l.name ORDER BY avg_ratio DESC, l.name LIMIT 1;",
            ["measure", "farm", "lote", "kpi"],
            ["advanced", "ratio", "ranking"],
            "hard",
        )
    )
    idx += 1
    tasks.append(
        make_task(
            f"pg_{idx:03d}",
            "Qual lote da fazenda Parousia tem a maior receita potencial média por data, calculada como produção multiplicada por preco_leite nas datas em que ambas as KPIs existem?",
            "WITH prod AS ("
            "SELECT lote_id, date_record, value AS production_value "
            "FROM public.measure m JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "WHERE k.name_kpi = 'Producao'"
            "), price AS ("
            "SELECT lote_id, date_record, value AS price_value "
            "FROM public.measure m JOIN public.kpi k ON k.id = m.id_kpi_mea "
            "WHERE k.name_kpi = 'preco_leite'"
            "), paired AS ("
            "SELECT p.lote_id, p.date_record, p.production_value, pr.price_value "
            "FROM prod p JOIN price pr "
            "ON pr.lote_id = p.lote_id AND pr.date_record = p.date_record"
            ") "
            "SELECT l.name AS lote_name, ROUND(AVG(paired.production_value * paired.price_value)::numeric, 4) AS avg_potential_revenue "
            "FROM paired "
            "JOIN public.lote l ON l.id = paired.lote_id "
            "GROUP BY l.name ORDER BY avg_potential_revenue DESC, l.name LIMIT 1;",
            ["measure", "farm", "lote", "kpi"],
            ["advanced", "derived-metric", "ranking"],
            "hard",
        )
    )
    return tasks


def generate_lote_kpi_monthly_tasks(start_idx, limit=50):
    tasks = []
    idx = start_idx
    kpis = ["Producao", "DEL", "Feed Cost", "Consumo", "fat", "pro", "vaca_mastite", "preco_leite"]
    months = [
        ("2026-01-01", "2026-02-01", "janeiro de 2026"),
        ("2026-02-01", "2026-03-01", "fevereiro de 2026"),
    ]
    aggs = [("AVG", "media"), ("SUM", "total"), ("MAX", "maximo"), ("MIN", "minimo")]

    for lote_name in LOTS:
        for kpi_name in kpis:
            for start_date, end_date, month_label in months:
                for agg_fn, agg_label in aggs:
                    if len(tasks) >= limit:
                        return tasks
                    task_difficulty = "easy" if len(tasks) < 80 else "medium"
                    tasks.append(
                        make_task(
                            f"pg_{idx:03d}",
                            f"Para o {lote_name}, qual o {agg_label} de {kpi_name} em {month_label}?",
                            "SELECT "
                            f"'{lote_name}' AS lote_name, "
                            f"'{kpi_name}' AS kpi_name, "
                            f"ROUND({agg_fn}(m.value)::numeric, 4) AS metric_value "
                            "FROM public.measure m "
                            "JOIN public.lote l ON l.id = m.lote_id "
                            "JOIN public.kpi k ON k.id = m.id_kpi_mea "
                            f"WHERE l.name = '{lote_name}' "
                            f"AND k.name_kpi = '{kpi_name}' "
                            f"AND m.date_record >= DATE '{start_date}' "
                            f"AND m.date_record < DATE '{end_date}';",
                            ["measure", "lote", "kpi"],
                            ["monthly", "aggregation", "lote", "kpi"],
                            task_difficulty,
                        )
                    )
                    idx += 1
    return tasks


def generate_lote_kpi_compare_tasks(start_idx, limit=50):
    tasks = []
    idx = start_idx
    kpis = ["Producao", "DEL", "Feed Cost", "Consumo", "fat", "pro", "vaca_mastite", "preco_leite"]
    aggs = [("AVG", "media"), ("SUM", "total"), ("MAX", "maximo"), ("MIN", "minimo")]

    for lote_name in LOTS:
        for kpi_name in kpis:
            for agg_fn, agg_label in aggs:
                if len(tasks) >= limit:
                    return tasks
                task_difficulty = "medium" if len(tasks) < 60 else "hard"
                tasks.append(
                    make_task(
                        f"pg_{idx:03d}",
                        f"Para o {lote_name}, qual a variacao absoluta do {agg_label} de {kpi_name} entre fevereiro e janeiro de 2026?",
                        "SELECT "
                        f"'{lote_name}' AS lote_name, "
                        f"'{kpi_name}' AS kpi_name, "
                        "jan_metric_value, "
                        "feb_metric_value, "
                        "ROUND((feb_metric_value - jan_metric_value)::numeric, 4) AS delta_value "
                        "FROM ("
                        "SELECT "
                        f"ROUND({agg_fn}(CASE WHEN m.date_record >= DATE '2026-01-01' AND m.date_record < DATE '2026-02-01' THEN m.value END)::numeric, 4) AS jan_metric_value, "
                        f"ROUND({agg_fn}(CASE WHEN m.date_record >= DATE '2026-02-01' AND m.date_record < DATE '2026-03-01' THEN m.value END)::numeric, 4) AS feb_metric_value "
                        "FROM public.measure m "
                        "JOIN public.lote l ON l.id = m.lote_id "
                        "JOIN public.kpi k ON k.id = m.id_kpi_mea "
                        f"WHERE l.name = '{lote_name}' "
                        f"AND k.name_kpi = '{kpi_name}'"
                        ") sub;",
                        ["measure", "lote", "kpi"],
                        ["comparison", "monthly", "lote", "kpi"],
                        task_difficulty,
                    )
                )
                idx += 1
    return tasks


def generate_schema_v2_tasks(start_idx, limit=24):
    tasks = []
    idx = start_idx

    static_specs = [
        (
            "Com base no JSON de perfil dos lotes, quantos lotes existem por região?",
            "SELECT lp.profile->>'region' AS region, COUNT(*) AS lot_count "
            "FROM public.lote_profile lp "
            "GROUP BY lp.profile->>'region' ORDER BY region;",
            ["lote_profile"],
            ["jsonb", "group-by", "profile"],
            "medium",
        ),
        (
            "Quais lotes possuem a flag de risco mastite no JSON de perfil?",
            "SELECT l.name AS lote_name "
            "FROM public.lote_profile lp "
            "JOIN public.lote l ON l.id = lp.lote_id "
            "WHERE (lp.profile->'risk_flags') ? 'mastite' "
            "ORDER BY l.name;",
            ["lote_profile", "lote"],
            ["jsonb", "filter", "risk-flags"],
            "medium",
        ),
        (
            "Quantas medições marcadas como backfill existem no histórico de eventos?",
            "SELECT COUNT(*) AS backfill_events "
            "FROM public.measure_event_history meh "
            "WHERE COALESCE((meh.payload->>'is_backfill')::boolean, false) = true;",
            ["measure_event_history"],
            ["history", "jsonb", "count"],
            "medium",
        ),
        (
            "Em fevereiro de 2026, qual KPI teve a maior média de quality_score na view enriquecida?",
            "SELECT k.name_kpi, ROUND(AVG(v.quality_score)::numeric, 4) AS avg_quality_score "
            "FROM public.v_measure_enriched v "
            "JOIN public.kpi k ON k.id = v.id_kpi_mea "
            "WHERE v.date_record >= DATE '2026-02-01' AND v.date_record < DATE '2026-03-01' "
            "GROUP BY k.name_kpi ORDER BY avg_quality_score DESC, k.name_kpi LIMIT 1;",
            ["v_measure_enriched", "kpi"],
            ["view", "quality", "ranking"],
            "hard",
        ),
        (
            "Na view mensal, qual lote tem maior média de produção em fevereiro de 2026?",
            "SELECT lote_name, avg_value "
            "FROM public.v_lote_kpi_monthly "
            "WHERE month_start = DATE '2026-02-01' AND name_kpi = 'Producao' "
            "ORDER BY avg_value DESC, lote_name LIMIT 1;",
            ["v_lote_kpi_monthly"],
            ["view", "monthly", "ranking"],
            "medium",
        ),
        (
            "Para o Lote A e KPI Producao, qual foi a variação de observações entre fevereiro e janeiro de 2026 na view mensal?",
            "SELECT jan.obs_count AS january_obs, feb.obs_count AS february_obs, "
            "(feb.obs_count - jan.obs_count) AS delta_obs "
            "FROM public.v_lote_kpi_monthly jan "
            "JOIN public.v_lote_kpi_monthly feb "
            "ON feb.lote_name = jan.lote_name AND feb.name_kpi = jan.name_kpi "
            "WHERE jan.lote_name = 'Lote A' AND jan.name_kpi = 'Producao' "
            "AND jan.month_start = DATE '2026-01-01' "
            "AND feb.month_start = DATE '2026-02-01';",
            ["v_lote_kpi_monthly"],
            ["view", "monthly", "comparison"],
            "hard",
        ),
    ]

    for question, sql_text, tables, tags, difficulty in static_specs:
        if len(tasks) >= limit:
            return tasks
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                question,
                sql_text,
                tables,
                tags,
                difficulty,
            )
        )
        idx += 1

    for lote_name in LOTS:
        if len(tasks) >= limit:
            return tasks
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                f"Na view mensal, qual a média de produção do {lote_name} em fevereiro de 2026?",
                "SELECT lote_name, avg_value "
                "FROM public.v_lote_kpi_monthly "
                f"WHERE lote_name = '{lote_name}' AND name_kpi = 'Producao' "
                "AND month_start = DATE '2026-02-01';",
                ["v_lote_kpi_monthly"],
                ["view", "monthly", "lote", "kpi"],
                "medium",
            )
        )
        idx += 1

        if len(tasks) >= limit:
            return tasks
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                f"Na view mensal, qual a variação absoluta da média de DEL do {lote_name} entre fevereiro e janeiro de 2026?",
                "SELECT jan.lote_name, jan.avg_value AS january_avg, feb.avg_value AS february_avg, "
                "ROUND((feb.avg_value - jan.avg_value)::numeric, 4) AS delta_value "
                "FROM public.v_lote_kpi_monthly jan "
                "JOIN public.v_lote_kpi_monthly feb "
                "ON feb.lote_name = jan.lote_name AND feb.name_kpi = jan.name_kpi "
                f"WHERE jan.lote_name = '{lote_name}' AND jan.name_kpi = 'DEL' "
                "AND jan.month_start = DATE '2026-01-01' "
                "AND feb.month_start = DATE '2026-02-01';",
                ["v_lote_kpi_monthly"],
                ["view", "monthly", "comparison", "kpi"],
                "hard",
            )
        )
        idx += 1

        if len(tasks) >= limit:
            return tasks
        tasks.append(
            make_task(
                f"pg_{idx:03d}",
                f"Entre janeiro e fevereiro de 2026, qual a média de quality_score para Feed Cost do {lote_name} na view enriquecida?",
                "SELECT l.name AS lote_name, ROUND(AVG(v.quality_score)::numeric, 4) AS avg_quality_score "
                "FROM public.v_measure_enriched v "
                "JOIN public.lote l ON l.id = v.lote_id "
                "JOIN public.kpi k ON k.id = v.id_kpi_mea "
                f"WHERE l.name = '{lote_name}' AND k.name_kpi = 'Feed Cost' "
                "AND v.date_record >= DATE '2026-01-01' AND v.date_record < DATE '2026-03-01' "
                "GROUP BY l.name;",
                ["v_measure_enriched", "lote", "kpi"],
                ["view", "quality", "kpi", "lote"],
                "hard",
            )
        )
        idx += 1

    return tasks


def main():
    tasks = []
    tasks.extend(generate_metadata_tasks())
    tasks.extend(generate_latest_tasks(11))
    tasks.extend(generate_latest_delta_tasks(21))
    tasks.extend(generate_aggregate_tasks(31))
    tasks.extend(generate_ranking_tasks(47))
    tasks.extend(generate_month_tasks(59))
    tasks.extend(generate_month_compare_tasks(71))
    tasks.extend(generate_latest_date_summary_tasks(79))
    tasks.extend(generate_dado_tasks(85))
    tasks.extend(generate_advanced_tasks(95))
    tasks.extend(generate_lote_kpi_monthly_tasks(101, limit=188))
    tasks.extend(generate_lote_kpi_compare_tasks(289, limit=188))
    tasks.extend(generate_schema_v2_tasks(477, limit=24))

    assert len(tasks) == 500, len(tasks)

    os.makedirs(os.path.dirname(TASKS_PATH), exist_ok=True)
    with open(TASKS_PATH, "w", encoding="utf-8") as handle:
        for item in tasks:
            handle.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"Wrote {len(tasks)} tasks to {TASKS_PATH}")


if __name__ == "__main__":
    main()
