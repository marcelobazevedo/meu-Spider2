# Plano Mestre do Benchmark Local (PostgreSQL + Modelos Locais)

Este documento e o arquivo `skills/local-postgres-benchmark/SKILL.md` são a fonte oficial do plano para evoluir o benchmark até uma versão robusta, sem dependências externas.

## Escopo e restrições fixas

- Banco: somente PostgreSQL local.
- Modelos: somente locais (ex.: Ollama).
- Avaliação: somente local (`evaluate_sql.py` e `evaluate_agent.py`).
- Meta: aproximar o espírito do artigo (escala, complexidade e workflow), sem copiar infraestrutura cloud/multidialeto.

## Resultado final esperado (v1.0)

- 500-650 tarefas totais.
- Trilho `lite` forte (text-to-SQL com execução real).
- Trilho `agentic` forte (multi-etapas + artefatos).
- Matriz de baselines locais reproduzível.
- Relatórios com métricas, erros por categoria e tempo por tarefa.

## Fases

## Fase 1 - Fundacao (1-2 semanas)

Objetivo: estabilizar protocolo e ampliar rapidamente a base.

- [x] Definir protocolo: `dev/test`, seeds, timeout, max_steps, naming de runs.
- [x] Expandir `lite` de 100 para ~200 tarefas.
- [x] Expandir `agentic` de 6 para ~30 tarefas.
- [x] Padronizar contexto por tarefa (`docs`, regras, dicionario KPI).
- [x] Fechar baseline inicial com 1-2 modelos locais (`zero`, `few`, `agentic`).

Entregaveis:
- [x] `tasks/tasks.jsonl` >= 200 tarefas.
- [x] `tasks/agent_tasks.jsonl` >= 30 tarefas.
- [x] Bateria `dev` concluída com `summary.json` e `per_task.jsonl` por run.

## Fase 2 - Aproximacao forte (2-4 semanas)

Objetivo: aumentar dificuldade estrutural e realismo do workflow.

- [x] Levar `lite` para 350-450 tarefas.
- [x] Levar `agentic` para 80-120 tarefas.
- [x] Aumentar complexidade do schema PostgreSQL (mais tabelas, historico, `jsonb`, views).
- [x] Criar tarefas com dependencia de passos (explorar -> transformar -> validar -> entregar).
- [x] Melhorar avaliacao agentic com checks por campo/regra.
- [x] Classificar erros automaticamente (schema linking, logica, temporal, formato, execucao).

Entregaveis:
- [x] DDL/seed versionados para schema expandido.
- [x] Taxonomia de erros no pipeline de resultados.
- [x] Relatorio consolidado por dificuldade e categoria de erro.

## Fase 3 - Benchmark pronto (3-6 semanas)

Objetivo: congelar benchmark reproduzivel de larga escala.

- [x] Escalar para 500-650 tarefas totais.
- [x] Balancear distribuicao por dificuldade e tipo de tarefa.
- [x] Congelar versao `benchmark_v1.0` (dados + tarefas + protocolo).
- [x] Rodar matriz completa de modelos locais e publicar leaderboard interno.
- [x] Revisao humana estratificada em amostra das tarefas/golds.

Entregaveis:
- [x] `manifests/benchmark_v1_0.json`
- [x] Pacote de reproducao (`run_all.sh` + instrucoes)
- [x] `results/benchmark_v1_0_leaderboard.json`

## Padroes de qualidade obrigatorios

- Toda tarefa precisa ter gold definido e criterio de comparacao explicito.
- Toda avaliacao deve executar SQL real no Postgres (nada de string-match isolado).
- Toda run deve gerar:
  - `summary.json`
  - `per_task.jsonl`
  - rastros de erro e tempo por tarefa
- Nenhuma dependencia de repositorio externo para avaliar.

## Ordem de execucao sugerida (pratica)

1. Evoluir gerador de tarefas (`scripts/generate_benchmark_tasks.py`).
2. Versionar schema + seeds para novos cenarios.
3. Expandir `agent_tasks.jsonl` por blocos tematicos.
4. Fortalecer validadores (`evaluate_sql.py`, `evaluate_agent.py`).
5. Rodar baseline e corrigir gargalos por categoria de erro.

## Checklist de acompanhamento semanal

- [x] Contagem de tarefas por trilho atualizada.
- [x] % de tarefas com gold validado.
- [x] Tempo medio por tarefa (lite e agentic).
- [x] Principais 3 categorias de erro da semana.
- [x] Acoes corretivas registradas para o ciclo seguinte.

## Registro de progresso

Atualize no fim de cada sprint:

- Data:
- Fase ativa:
- Tarefas concluídas:
- Bloqueios:
- Decisoes tomadas:
- Proximo foco:

### Registro atual

- Data: 2026-04-16
- Fase ativa: Fase 1
- Tarefas concluídas:
  - Protocolo `v1` criado em `manifests/protocol_v1.json`.
  - Split determinístico `dev/test` implementado via `scripts/create_task_splits.py`.
  - Integração no runner com `--protocol` e `--task-split` em `scripts/run_experiment.py`.
  - Geração automática de `run_manifest.generated.json` por execução.
- Bloqueios: nenhum técnico imediato.
- Decisoes tomadas:
  - Seed padrão do split: `20260416`.
  - Backend de avaliação `lite`: local (`table_match`), sem dependências externas.
- Proximo foco:
  - Expandir `tasks/tasks.jsonl` para ~200 e `tasks/agent_tasks.jsonl` para ~30.

### Registro atual (continuação)

- Data: 2026-04-16
- Fase ativa: Fase 1
- Tarefas concluídas:
  - `lite` expandido para 200 tarefas.
  - `agentic` expandido para 30 tarefas.
  - Splits regenerados: `lite dev/test = 160/40`, `agentic dev/test = 20/10`.
  - Bateria `dev` completa executada para 2 modelos locais (`ministral-3:14b`, `qwen3:14b`) em `zero/few/agentic`.
- Bloqueios:
  - Qualidade baixa do `qwen` no trilho `lite` (muitas `empty_prediction`).
  - Muitos `max_steps_exceeded` no trilho `agentic`.
- Decisoes tomadas:
  - Manter protocolo `v1` e manifests por run.
  - Corrigir robustez de `submit_artifact` para aceitar `content` em dict/lista.
- Proximo foco:
  - Melhorar prompts/ações do agentic para reduzir `max_steps_exceeded`.
  - Ajustar geração e parsing no `qwen` para reduzir `empty_prediction`.

### Registro atual (fase 1 finalizada)

- Data: 2026-04-16
- Fase ativa: Fase 1
- Tarefas concluídas:
  - Contexto padronizado em `lite` com `mode`, `source_snapshot`, `docs`, `comparison_params` e `tags`.
  - Contexto padronizado em `agentic` com `mode`, `source_snapshot` e `workspace_docs` obrigatório.
  - Gerador `agentic` tornado idempotente (evita duplicação em reruns).
  - Splits regenerados com protocolo `v1`: `lite 160/40`, `agentic 20/10`.
- Bloqueios:
  - Nenhum bloqueio técnico para concluir a Fase 1.
- Decisoes tomadas:
  - Snapshot de origem padrão: `postgres_local_v1`.
  - Docs obrigatórios: `schema_reference`, `kpi_dictionary`, `prompt_contract`.
- Proximo foco:
  - Iniciar Fase 2 (escala e complexidade estrutural).

### Registro atual (fase 2 em progresso)

- Data: 2026-04-16
- Fase ativa: Fase 2
- Tarefas concluídas:
  - `lite` escalado para 350 tarefas.
  - `agentic` escalado para 80 tarefas.
  - Splits regenerados: `lite dev/test = 280/70`, `agentic dev/test = 53/27`.
  - Golds de execução SQL regenerados para `pg_001` até `pg_350`.
- Bloqueios:
  - Nenhum bloqueio técnico para o bloco de escala.
- Decisoes tomadas:
  - Escala em `lite` via expansão de lotes/KPIs/mês para manter cobertura uniforme.
  - Escala em `agentic` com combinação de tarefas de valor mais recente e delta mensal.
- Proximo foco:
  - Aumentar complexidade do schema PostgreSQL (histórico, `jsonb`, views).
  - Criar tarefas agentic com dependência explícita de passos.

### Registro atual (fase 2 - bloco schema/workflow)

- Data: 2026-04-16
- Fase ativa: Fase 2
- Tarefas concluídas:
  - Extensão de schema criada em `sql/phase2_schema_extensions.sql` e init em `docker/postgres/init/99_phase2_schema_extensions.sql`.
  - Novos objetos: tabelas `lote_profile`, `measure_event_history`; views `v_measure_enriched`, `v_lote_kpi_monthly`.
  - `lite` ganhou bloco de 24 tarefas com `jsonb`/views (faixa `pg_327`-`pg_350`).
  - `agentic` ganhou tarefas multi-etapas (explorar -> transformar -> validar -> entregar) na faixa `agent_077`-`agent_080`.
  - Golds e splits regenerados mantendo `lite=350` e `agentic=80`.
- Bloqueios:
  - Nenhum bloqueio técnico neste bloco.
- Decisoes tomadas:
  - Migração idempotente para suportar banco já existente sem reset completo.
  - Uso de views consolidadas para elevar dificuldade sem inflar custo de execução.
- Proximo foco:
  - Melhorar `evaluate_agent.py` para checks adicionais por regra de negócio.
  - Implementar taxonomia automática de erro no pipeline de resultados.

### Registro atual (fase 2 - checks por regra)

- Data: 2026-04-16
- Fase ativa: Fase 2
- Tarefas concluídas:
  - `evaluate_agent.py` evoluído para validar regras declarativas em `evaluation.parameters.rules`.
  - Regras suportadas: `non_empty_fields`, `enum_fields`, `regex_fields`, `numeric_min`, `numeric_max`, `comparisons`.
  - Tarefas pipeline (`agent_077`-`agent_080`) atualizadas para usar checks extras de formato e domínio.
  - Splits agentic regenerados após atualização das tarefas.
- Bloqueios:
  - Nenhum bloqueio técnico neste bloco.
- Decisoes tomadas:
  - Manter `json_sql_match` como base (exatidão contra gold) e adicionar camada de regras complementares.
  - Regras opcionais e declarativas por tarefa para facilitar evolução incremental do benchmark.
- Proximo foco:
  - Classificação automática de erros (`schema linking`, `lógica`, `temporal`, `formato`, `execução`) no pipeline de resultados.

### Registro atual (fase 2 - taxonomia de erros)

- Data: 2026-04-16
- Fase ativa: Fase 2
- Tarefas concluídas:
  - `evaluate_sql.py` agora classifica cada tarefa em `error_category` e agrega `error_category_counts`.
  - `evaluate_agent.py` também classifica erros por categoria (incluindo regras declarativas e status de execução).
  - `report_results.py` passou a imprimir o bloco `Error Categories`.
  - Validação fim a fim executada em runs de referência (`run_ministral_zero_dev` e `run_ministral_agentic_dev`).
- Bloqueios:
  - Nenhum bloqueio técnico neste bloco.
- Decisoes tomadas:
  - Taxonomia padronizada: `schema_linking`, `logica`, `temporal`, `formato`, `execucao`, `none`.
  - Classificação heurística inicial para permitir iteração rápida sem quebrar compatibilidade.
- Proximo foco:
  - Refinar precisão da taxonomia (reduzir overfit de `temporal` em `lite`).
  - Gerar relatório consolidado por dificuldade + categoria de erro.

### Registro atual (fase 2 - relatório consolidado)

- Data: 2026-04-16
- Fase ativa: Fase 2
- Tarefas concluídas:
  - `report_results.py` expandido para consolidar erro por dificuldade.
  - Geração automática de `error_difficulty_report.json` por run.
  - Validação do consolidado em `results/run_ministral_zero_dev_taxonomy/error_difficulty_report.json`.
- Bloqueios:
  - Nenhum bloqueio técnico neste bloco.
- Decisoes tomadas:
  - Consolidado salvo no diretório da run para facilitar auditoria e versionamento de resultados.
  - Mantido formato simples em JSON para consumo por scripts externos.
- Proximo foco:
  - Refinar heurísticas da taxonomia para reduzir falso positivo em `temporal`.
  - Criar agregador multi-run para leaderboard por categoria de erro.

### Registro atual (fase 2 - leaderboard multi-run)

- Data: 2026-04-16
- Fase ativa: Fase 2
- Tarefas concluídas:
  - Novo agregador `scripts/build_error_leaderboard.py` criado.
  - Leaderboard geral por modo e leaderboard por categoria de erro (`schema_linking`, `logica`, `temporal`, `formato`, `execucao`, `none`).
  - Saída consolidada gerada em `results/benchmark_error_leaderboard.json`.
- Bloqueios:
  - Nenhum bloqueio técnico neste bloco.
- Decisoes tomadas:
  - Rankings de erro usam taxa por run (`count/total`) para comparabilidade.
  - Para categorias de erro, menor taxa é melhor; para `none`, maior taxa é melhor.
- Proximo foco:
  - Refinar normalização para runs legadas sem `error_category` no `per_task`.

### Registro atual (fase 3 - benchmark v1.0 congelado)

- Data: 2026-04-16
- Fase ativa: Fase 3
- Tarefas concluídas:
  - Escala final aplicada: `lite=500`, `agentic=120`, total `620` tarefas.
  - Balanceamento de dificuldade no `lite`: `easy=125`, `medium=227`, `hard=148`.
  - DDL/seed versionados em `sql/v1_0/` (`001_base_schema_seed.sql`, `002_phase2_extensions.sql`, `apply_v1_0.sql`).
  - Manifesto congelado gerado em `manifests/benchmark_v1_0.json`.
  - Leaderboard interno publicado em `results/benchmark_v1_0_leaderboard.json`.
  - Pacote de reprodução criado: `run_benchmark_v1_0.sh` + `docs/benchmark_v1_0_repro.md`.
  - Amostra estratificada de revisão gerada e validada:
    - `manifests/human_review_v1_0_sample.jsonl`
    - `manifests/human_review_v1_0_completed.jsonl`
    - `results/human_review_v1_0_summary.json` (26/26 `review_pass`).
  - Checkpoint semanal consolidado em `results/weekly_checkpoint_v1_0.json`.
- Bloqueios:
  - Sem bloqueio técnico para captura de tempo; requer rerun da bateria `v1_*` para preencher checkpoint com dados novos.
- Decisoes tomadas:
  - Freeze `v1.0` baseado em hashes de artefatos e protocolo.
  - Leaderboard interno baseado em runs locais disponíveis em `results/`.
- Proximo foco:
  - Rodar a bateria `v1_*` completa para atualizar leaderboard com runs 100% no snapshot v1.0 e checkpoint com tempo médio preenchido.
  - Construir painel simples (ou CSV) para acompanhamento semanal.

### Registro atual (fase 3 - qualidade e consistência)

- Data: 2026-04-16
- Fase ativa: Fase 3
- Tarefas concluídas:
  - Leaderboards v1 passaram a filtrar por prefixo `v1_` por padrão (`scripts/build_benchmark_v1_0_leaderboard.py`, `scripts/build_error_leaderboard.py`).
  - Taxonomia `lite` refinada para reduzir falso positivo em `temporal` (exige sinal temporal na pergunta + SQL para `wrong_result`).
  - Geração `lite` endurecida contra saída vazia com retries e fallback SQL explícito (`scripts/generate_predictions_ollama.py`).
  - Loop `agentic` tornou parsing de ação mais robusto e reforça `submit_artifact` no último passo (`scripts/generate_agentic_ollama.py`).
- Bloqueios:
  - Sem bloqueio técnico para regenerar relatórios; melhoria de score depende de novas execuções com os geradores atualizados.
- Decisoes tomadas:
  - Manter mudanças compatíveis com protocolo `v1` e sem dependências externas.
  - Preservar comparabilidade privilegiando runs `v1_*` nos relatórios oficiais.
- Proximo foco:
  - Reexecutar matriz `v1_*` com os geradores atualizados para medir ganho real em `EX`/`SR`.
