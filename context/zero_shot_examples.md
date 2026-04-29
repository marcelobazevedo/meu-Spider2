# Zero-Shot Grounding (Schema + Contract)

CORE_TABLES = ["measure", "kpi", "lote", "farm", "dado_complementar", "measure_event_history"]

SCHEMA REAL (PostgreSQL):
- measure(id, id_kpi_mea, lote_id, farm_id, date_record, value)
- kpi(id, name_kpi, type_kpi, type_measure, id_objective_kpi)
- lote(id, name, type)
- farm(id, name, location, ideagri)
- dado_complementar(id, atributo, data_ref, value)
- measure_event_history(id, measure_id, event_type, event_at, payload)

REGRAS CRÍTICAS:
- Use SQL PostgreSQL.
- Use apenas tabelas/colunas reais acima.
- Para KPI, use JOIN measure->kpi por k.id = m.id_kpi_mea e filtre por k.name_kpi.
- Para perguntas por lote, use JOIN lote e GROUP BY/ORDER BY determinístico quando necessário.
- Para "mais recente de cada lote", use DISTINCT ON (l.id) com ORDER BY l.id, m.date_record DESC.
- Para mensal, use DATE_TRUNC('month', ... )::date.
- Retorne apenas SQL puro entre ```sql ... ```.
- Em `ORDER BY`, use coluna qualificada (`m.date_record`) ou alias real do `SELECT` atual.
- Nunca use `ORDER BY ... data_record` sem qualificação quando houver aliases de tabela.

REGRAS OPERACIONAIS (BENCHMARK ATUAL):
- Use nomes exatos de KPI em `k.name_kpi` (case-sensitive em texto): `Producao`, `Consumo`, `consumo_medio`, `Receita do Leite`, `preco_leite`, `Feed Cost`, `Feed Efficiency`, `DEL`, `Marmitas`, `Total Feed Cost`, `vaca_mastite`, `fat`, `pro`.
- Para perguntas da fazenda Parousia, sempre filtre `f.name = 'Parousia'`.
- Se a pergunta não citar explicitamente outra fazenda, assuma `f.name = 'Parousia'` por padrão neste benchmark.
- `farm_id` pertence a `measure` (não use `l.farm_id`).
- Para "mais recente do lote X", use `ORDER BY m.date_record DESC LIMIT 1`.
- Para "mais recente de cada lote", use `DISTINCT ON (l.id)` e preserve saída `lote, valor, data`.
- Para janela mensal de janeiro/fevereiro de 2026, use intervalo semiaberto com `>= DATE` e `< DATE`.
- Para perguntas escalares (total/diferença), retorne 1 linha e 1 coluna final.
- Para diferença "A menos B", agregue em CTE por lote e subtraia no SELECT final.
- Para top-3, use `ORDER BY m.value DESC LIMIT 3` e inclua contexto (`lote`, `data`, `valor`).
- Para top-3 com desempate, prefira `ORDER BY m.value DESC, m.date_record DESC`.
- Para `dado_complementar` por atributo mais recente, use `DISTINCT ON (atributo)` com `ORDER BY atributo, data_ref DESC`.
- Não use views (`v_...`, `v_syn_...`) na geração.
- `is_backfill` NÃO pertence a `measure m`; use via `measure_event_history.payload`.
- Para `quality_score`, use `measure_event_history.payload->>'quality_score'` com cast numérico.
- `flag_recomposicao_historico` não é coluna válida no schema atual.
- Evite SQL de outros dialetos: não use `TOP`, `strftime`, `NVL`, `QUALIFY`.

MAPEAMENTO ANTI-DERIVA (texto da pergunta -> `k.name_kpi` real):
- "volume produzido", "produção total", "produção diária" -> `Producao`
- "ingestão", "consumo total" -> `Consumo`
- "consumo por animal" -> `consumo_medio`
- "faturamento com leite", "receita do leite" -> `Receita do Leite`
- "preço do leite", "venda do litro" -> `preco_leite`
- "custo de alimentação" -> `Feed Cost`

NUNCA usar aliases semânticos como valor literal de `k.name_kpi`:
- errado: `Volume Produzido`, `Ingestão`, `Total Ingestion`, `Faturamento Leite`, `Venda do litro`
- correto: usar sempre os nomes reais listados acima.

REGRAS DE CONSISTÊNCIA PARA EX:
- Se houver `JOIN farm f`, não deixe filtro de fazenda ausente em perguntas desse benchmark; use `f.name = 'Parousia'` quando não houver outra fazenda explícita.
- Para perguntas complementares de data mais recente global, use `WHERE data_ref = (SELECT MAX(data_ref) ...)`.
- Para perguntas complementares por atributo, mantenha ordenação estável por `atributo`.

REGRAS-CHAVE PARA PERGUNTAS DE QUALIDADE/COMPLEMENTAR:
- Se a pergunta contiver `nota de qualidade`, NUNCA use `m.value` como proxy; use somente `quality_score` de `measure_event_history.payload`.
- Se a pergunta contiver `indicador complementar`, a tabela primária deve ser `public.dado_complementar` (chave de agrupamento: `atributo`).
- Para `mais recente de cada indicador complementar`, partição/ordenação deve ser por `atributo` + `data_ref DESC`.
- Para `acima da média histórica do próprio indicador`, compare `último valor por atributo` vs `AVG(value) por atributo` dentro de `dado_complementar`.
- Para `mais recente por lote com nota de qualidade`, projete exatamente: `lote`, `dia/data`, `valor`, `nota_qualidade`.
