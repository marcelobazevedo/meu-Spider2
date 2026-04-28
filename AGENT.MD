# Pipeline do Agente (`agent`) - Explicação Completa

Este documento descreve, em detalhes, como funciona a pipeline do modo `agent` neste projeto.
Ele está alinhado com o fluxo canônico descrito no `README.md`.

## Visão Geral

No modo `agent`, cada tarefa (`pg_001`, `pg_002`, etc.) passa por um **grafo de estados** com etapas de:

1. exploração de contexto,
2. planejamento,
3. geração de SQL,
4. execução/repair,
5. reflexão,
6. persistência.

O objetivo é gerar um SQL válido e com resultado correto para comparação contra o gold.

---

## Comandos Canônicos (alinhado ao README)

Executar benchmark completo:

```bash
./benchmark.sh all
```

Executar apenas `agent`:

```bash
./benchmark.sh agent
```

Executar manualmente geração + avaliação (`agent`):

```bash
UV_CACHE_DIR=.uv-cache uv run python scripts/run_benchmark.py --mode agent
UV_CACHE_DIR=.uv-cache uv run python scripts/evaluate_results.py --mode agent
```

Comparativo final:

```bash
UV_CACHE_DIR=.uv-cache uv run python scripts/compare_results.py
```

Boas práticas operacionais:

1. usar `--output-dir` novo por rodada para evitar artefatos antigos;
2. usar `--resume` apenas quando a intenção for continuar a mesma rodada;
3. usar `--skip-preflight` só em debug.

---

## 1) Ponto de entrada

O fluxo começa em:

- `scripts/run_benchmark.py` (`--mode agent`)

Esse script:

1. carrega `config.json`,
2. prepara contexto dinâmico de erro por modelo,
3. cria o cliente do modelo (`ChatOllama`),
4. roda preflight,
5. processa cada tarefa.

---

## 2) Preparação dinâmica de contexto por modelo

Antes de executar as tasks, o runner chama utilitários de:

- `scripts/model_error_analysis.py`

Essas rotinas:

1. garantem que existe `context/error_analysis_template.md`,
2. garantem/criam `context/error_analysis_<modelo>.md` (baseado no `model.name` atual),
3. normalizam a allowlist de contexto para incluir automaticamente:
   - `error_analysis_template.md`
   - `error_analysis_<modelo>.md`

Com isso, ao trocar modelo, o arquivo de análise específico é criado/selecionado sem ajuste manual.

---

## 3) Preflight (checagem de saúde)

Ainda no `run_benchmark.py`, antes das tasks:

1. testa SQL no Postgres (`SELECT 1`),
2. testa conectividade do modelo com uma chamada curta.

Se falhar aqui, o run é interrompido cedo.

---

## 4) Loop por tarefa

Para cada task:

1. monta diretório de saída (`predictions/<mode>/<task_id>/`),
2. inicializa estado do agente,
3. executa o grafo em `scripts/spider_graph/graph.py`.

### Estado principal

O estado (`SpiderState`) guarda, entre outros:

- pergunta,
- tabelas candidatas,
- contexto de schema/amostras,
- candidatos SQL,
- erros observados,
- SQL final,
- status de validação,
- métricas por etapa.

---

## 5) Grafo de execução (ordem dos nós)

A pipeline é:

1. `explorer`
2. `schema_linker`
3. `planner`
4. `sql_generator`
5. `executor_repair`
6. `reflection`
7. `persistence`

Roteamento após `executor_repair`:

- se validou ou erro fatal: segue para `reflection`;
- se não validou e ainda há tentativas: volta para `explorer`.

---

## 6) Nó `explorer`

Arquivo: `scripts/spider_graph/nodes.py`

Funções principais:

1. reduz tabela candidata para as mais relevantes,
2. carrega dicionário semântico (`kpi_dictionary.md`),
3. consulta memória prévia no banco (`agent_knowledge`),
4. atualiza/consulta catálogo persistente de schema/amostra,
5. carrega snippets de `context/*` (allowlist),
6. carrega few-shot relevantes dinamicamente (top-K por similaridade),
7. injeta todo esse contexto em mensagem de sistema.

Resumo: este nó constrói o “pacote de grounding” que evita alucinação.

---

## 7) Few-shot no grafo (embutido no `explorer`)

Importante: o few-shot no modo `agent` **não** é um nó separado do grafo.

Ele acontece dentro do `explorer_node` em 3 passos:

1. o conteúdo de `context/few_shot_examples.md` é dividido por blocos (`## Example N`);
2. os blocos são ranqueados por similaridade com:
   - tokens da pergunta atual,
   - tabelas candidatas da task;
3. o top-K selecionado entra em `state["few_shot_context"]`.

Depois disso:

1. `planner_node` consome `few_shot_context` para montar o plano;
2. `sql_generator_node` consome `few_shot_context` para gerar SQL.

Consequência prática:

- o repositório de exemplos é estático;
- o subconjunto usado por task é dinâmico, recalculado em cada execução.

---

## 8) Nó `schema_linker`

Também em `nodes.py`.

1. levanta colunas reais por tabela,
2. ranqueia tabelas por relevância com base nos tokens da pergunta,
3. monta plano de joins/filtros candidatos,
4. grava `schema_linking_plan` no estado.

Resumo: transforma linguagem natural em estrutura relacional provável.

---

## 9) Nó `planner`

1. chama LLM para gerar um plano em JSON estruturado,
2. usa schema, amostra, few-shot e hints de intenção,
3. não gera SQL final aqui; gera plano intermediário.

Resumo: separa “planejar” de “escrever SQL”.

---

## 10) Nó `sql_generator`

1. pede ao LLM até 3 candidatos SQL,
2. extrai SQL de blocos/respostas,
3. aplica reparos simples de compatibilidade,
4. aplica guardrails:
   - schema real (tabela/coluna),
   - regras de intenção da pergunta,
   - contrato de saída (shape/ordem quando aplicável).

Se nada passar, define `retry_hint` e volta no ciclo.

Resumo: gera candidatos, filtra os inválidos cedo e mantém só SQL promissor.

---

## 11) Nó `executor_repair`

Este é o núcleo de robustez.

### 11.1 Execução do candidato

1. executa SQL no Postgres,
2. se executar, valida contrato do CSV resultante (quando estrito),
3. se passar, marca `validated=True` e encerra task.

### 11.2 Repair orientado por erro

Se falhar:

1. coleta erro do banco,
2. chama LLM com prompt de repair,
3. reforça regras críticas (ex.: evitar agregação aninhada inválida),
4. tenta novo SQL reparado,
5. reexecuta e revalida.

Se esgotar tentativas, registra erro fatal/retry.

Resumo: execução guiada por erro real, não só por plausibilidade textual.

---

## 12) Nó `reflection`

1. analisa o histórico da task,
2. extrai fatos úteis (mapeamentos técnicos),
3. prepara fatos para persistência.

Resumo: converte execução em aprendizado reutilizável.

---

## 13) Nó `persistence`

Persistência em banco (`agent_knowledge` e catálogo relacionado):

1. fatos extraídos,
2. SQL final validado (`task_sql::<task_id>`),
3. métricas por etapa (`task_metrics::<task_id>`).

Resumo: memória de longo prazo para acelerar rodadas futuras.

---

## 14) Artefatos por tarefa

Ao final de cada task, o runner grava:

- `predictions/<mode>/<task_id>/<task_id>.sql` (se sucesso),
- `predictions/<mode>/<task_id>/status.json` (sempre).

`status.json` guarda sucesso/erro, retries, validação e métricas.

---

## 15) Registro dinâmico de erro em runtime (few-shot e agent)

Durante `run_benchmark.py`:

- para `few-shot` e `agent`, quando uma task falha, é adicionado `Runtime Event` em `error_analysis_<modelo>.md`.

Importante:

- sucesso não é registrado (arquivo focado em erro).
- `zero-shot` não gera `Runtime Event` nesse mecanismo.

---

## 16) Avaliação pós-geração

Arquivo: `scripts/evaluate_results.py`

Para cada task:

1. carrega SQL previsto,
2. executa SQL e gera CSV previsto,
3. compara com CSV gold,
4. calcula métricas:
   - `EM` (exact text match normalizado),
   - `EX` (execution match),
   - `EX value` (valor por índice),
   - Levenshtein,
   - VES.

Gera:

- `predictions/<mode>/evaluation_report.json`.

---

## 17) Taxonomia automática de erro por rodada

Ainda no `evaluate_results.py`, ao final:

1. consolida erros por categoria (`Auto Taxonomy`) no `error_analysis_<modelo>.md`,
2. inclui:
   - contagem por categoria,
   - exemplos de tasks com erro,
   - sugestões objetivas de intervenção.

Importante:

- acertos (`ex=1`) não entram na taxonomia;
- o fluxo atual não grava `Auto Snapshot`, apenas taxonomia orientada a erro.
- a função `append_model_eval_snapshot` existe no módulo, mas está ociosa (não é chamada no pipeline atual).

Categorias típicas:

- `schema_grounding_error`
- `output_contract_error`
- `aggregation_logic_error`
- `sql_syntax_error`
- `generation_failure`
- `timeout_error`
- `missing_prediction`
- `wrong_result`

---

## 18) Diferença entre few-shot e agent

### `few-shot`

- usa `run_few_shot(...)` com **todo** o conteúdo de `context/few_shot_examples.md` como system prompt;
- não aplica seleção dinâmica top-K por pergunta;
- não usa grafo completo de exploração/repair.

### `agent`

- usa grafo completo,
- executa/valida/repair em loop,
- seleciona few-shot dinamicamente por pergunta dentro do `explorer_node`,
- persiste aprendizado no banco,
- tende a maior robustez em EX.

---

## 19) Como evitar resultados inflados por artefato antigo

Boas práticas:

1. usar `--output-dir` novo por run,
2. evitar avaliar diretório com SQLs antigos misturados,
3. conferir `status.json` vs SQL gerado no mesmo ciclo.
4. quando necessário, limpar `predictions/` antes de um experimento novo.

---

## 20) Arquivos-chave da pipeline

- Runner: `scripts/run_benchmark.py`
- Avaliação: `scripts/evaluate_results.py`
- Grafo: `scripts/spider_graph/graph.py`
- Nós: `scripts/spider_graph/nodes.py`
- Ferramentas DB/memória: `scripts/spider_graph/tools.py`
- Tipos de estado: `scripts/spider_graph/state.py`
- Análise dinâmica por modelo: `scripts/model_error_analysis.py`
- Contexto: `context/*.md`
- Prompt base do agente: `prompts/spider_graph_system_prompt.txt`

---

## 21) Fonte de Verdade no Código

Para validar comportamento atual sem ambiguidade, consulte:

1. Entrada e loop de execução por task:
   - `scripts/run_benchmark.py`
2. Registro de erro em runtime (`few-shot`/`agent`, apenas falhas):
   - `scripts/run_benchmark.py` (chamada de `append_runtime_task_event`)
3. Seleção dinâmica de few-shot no agente:
   - `scripts/spider_graph/nodes.py`
   - funções `_split_few_shot_examples` e `_load_relevant_few_shot_examples`
4. Injeção de `few_shot_context` no planner e sql_generator:
   - `scripts/spider_graph/nodes.py` (`planner_node`, `sql_generator_node`)
5. Guardrails + execução/repair:
   - `scripts/spider_graph/nodes.py` (`sql_generator_node`, `executor_repair_node`)
6. Avaliação e métricas (`EM/EX/Levenshtein/VES`):
   - `scripts/evaluate_results.py`
7. Taxonomia automática de erro por rodada:
   - `scripts/evaluate_results.py` (chamada de `append_model_eval_taxonomy`)
   - `scripts/model_error_analysis.py` (função `append_model_eval_taxonomy`)
   - nota: `append_model_eval_snapshot` existe no módulo, mas não é usado no fluxo atual
8. Arquivo de erro por modelo e allowlist dinâmica:
   - `scripts/model_error_analysis.py` (`ensure_model_error_analysis_file`, `normalize_context_allowlist`)
   - `scripts/spider_graph/nodes.py` (uso da allowlist normalizada)

---

## 22) Resumo executivo

A pipeline do `agent` combina:

1. grounding forte (schema + dicionário + memória),
2. planejamento estruturado,
3. geração multi-candidato,
4. execução com repair guiado por erro real,
5. persistência de aprendizado,
6. taxonomia dinâmica de erro por modelo.

Esse conjunto é o motivo de o `agent` geralmente superar `zero-shot` e `few-shot` em `EX` quando o fluxo está limpo e sem mistura de artefatos.

---

## 23) Mapa de Terminologia (README x AGENT)

Para manter consistência entre documentos:

- `agent` = modo em grafo (`scripts/spider_graph/*`) acionado por `run_benchmark.py --mode agent`.
- `few-shot` (modo) = prompt único com arquivo completo `context/few_shot_examples.md`.
- `few-shot dinâmico` = seleção top-K por tarefa dentro do `explorer_node` no modo `agent`.
- `SR` = taxa de tarefas com SQL gerado.
- `EX` = acerto por execução e comparação de CSV.
