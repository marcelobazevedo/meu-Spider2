# meu-Spider2

Benchmark local NL2SQL para PostgreSQL com 3 modos de geração:
- `zero-shot`
- `few-shot`
- `agent` (pipeline em grafo com exploração, planner, geração, execução+repair e persistência)

## Visão rápida

O fluxo principal do projeto é:
1. gerar SQL por tarefa (`scripts/run_benchmark.py`)
2. executar e avaliar contra gold CSV (`scripts/evaluate_results.py`)
3. comparar os modos (`scripts/compare_results.py`)

Wrapper de execução: `benchmark.sh`.

## Pré-requisitos

- Docker + Docker Compose
- `uv` (gerenciamento Python)
- Ollama ativo com o modelo configurado em `config.json`

Configuração de banco/modelo/agent: `config.json`.

## Subir ambiente

```bash
docker compose up -d
```

O Postgres sobe na porta `54329` e executa automaticamente:
- `docker/postgres/init/recorte_fazenda.sql`
- `docker/postgres/init/99_phase2_schema_extensions.sql`

## Execução do benchmark

Executar todos os modos:

```bash
./benchmark.sh all
```

Executar modo único:

```bash
./benchmark.sh zero-shot
./benchmark.sh few-shot
./benchmark.sh agent
```

Executar N iterações:

```bash
./benchmark.sh 3 all
./benchmark.sh 5 agent
```

## Protocolos A/B (recomendado para relatório)

- Protocolo A (20 perguntas manuais): `tasks/benchmark_tasks_20.jsonl`
- Protocolo B (50 perguntas sintéticas): `tasks/benchmark_tasks.jsonl`

Runner dedicado:

```bash
./run_protocols.sh A
./run_protocols.sh B
./run_protocols.sh all
```

Saídas:
- `predictions_protocol_A/results_comparison.md`
- `predictions_protocol_B/results_comparison.md`

Flags úteis:
- `--skip-preflight`: pula checagens iniciais de SQL/modelo.
- `--resume`: reaproveita tarefas já concluídas no `output-dir`.
- `--output-dir <dir>`: muda raiz de saída (padrão: `predictions`).

Exemplo:

```bash
./benchmark.sh agent --output-dir predictions_run_2026_04_24 --skip-preflight
```

## Execução manual (sem wrapper)

Geração:

```bash
UV_CACHE_DIR=.uv-cache uv run python scripts/run_benchmark.py --mode agent
```

Avaliação:

```bash
UV_CACHE_DIR=.uv-cache uv run python scripts/evaluate_results.py --mode agent
```

Comparativo final:

```bash
UV_CACHE_DIR=.uv-cache uv run python scripts/compare_results.py
```

## Artefatos gerados

- `predictions/<mode>/<task_id>/<task_id>.sql`
- `predictions/<mode>/<task_id>/status.json`
- `predictions/<mode>/evaluation_report.json`
- `results_comparison.md`

Observação importante: use `--output-dir` novo ou limpe `predictions/` entre rodadas para evitar mistura com artefatos antigos.

## Modos e few-shot

- `few-shot` (modo): injeta o conteúdo completo de `context/few_shot_examples.md` no prompt.
- `agent`: usa seleção contextual dinâmica de few-shot (top-K por similaridade da pergunta/tabelas), implementada em `scripts/spider_graph/nodes.py` (`_load_relevant_few_shot_examples`).

## Contexto dinâmico por modelo

Em tempo de execução, o projeto garante contexto de erro específico por modelo:
- `context/error_analysis_template.md` (base)
- `context/error_analysis_<modelo>.md` (gerado automaticamente)

Integração em:
- `scripts/run_benchmark.py`
- `scripts/evaluate_results.py`
- `scripts/model_error_analysis.py`

Somente eventos de erro são registrados dinamicamente (sucessos não são gravados nesse arquivo).

## Preparação de tarefas e gold

Gerar tarefas a partir da planilha:

```bash
./cria_tasks.sh all
```

Gerar gold CSV (pasta `gold/`):

```bash
./criar_gold.sh
```

Alternativa direta:

```bash
UV_CACHE_DIR=.uv-cache uv run python scripts/export_gold_csv_only.py --config config.json --tasks tasks/benchmark_tasks.jsonl --output-dir gold
```

## Modo agent (pipeline)

Grafo definido em `scripts/spider_graph/graph.py`:

`explorer -> schema_linker -> planner -> sql_generator -> executor_repair -> reflection -> persistence`

Pontos centrais:
- guardrails de schema/intenção/contrato de saída em `scripts/spider_graph/nodes.py`
- repair guiado por erro de execução
- persistência de aprendizado no banco (`agent_knowledge` e `agent_db_catalog`)
- geração SQL em **tabelas base** (sem views)

Documentação detalhada: `AGENT.MD`.

Protocolo metodológico: `docs/PROTOCOL_METHOD.md`.

## Métricas

No `evaluation_report.json`:
- `SR` (success rate de geração de SQL)
- `EM` (exact match textual normalizado)
- `EX` (execution accuracy por comparação de CSV)
- `EX value` (comparação só de valores)
- `Levenshtein`
- `VES`

## Troubleshooting rápido

- Erro de cache do `uv` em ambiente restrito:
  - rode com `UV_CACHE_DIR=.uv-cache`.
- Se o agente parecer “acertar demais” após falhas:
  - valide se não há SQL antigo em `predictions/<mode>/<task_id>/`.
- Para afrouxar guardrails de contrato (debug):
  - `SPIDER_STRICT_OUTPUT_CONTRACT=0`.
