# KPI Dictionary

This is a light business dictionary for grounding language to the real `kpi.name_kpi` values.

## Direct mappings

- `fat` -> percentual de gordura no leite
- `pro` -> percentual de proteína no leite
- `preco_leite` -> preço pago por 1 litro ou kilo de leite
- `Animais` -> número de animais
- `Marmitas` -> é uma porção de alimento que é fornecida para um animal. Ela é um Mix de vários ingredientes que geralmente são definidos na dieta dos animais por um nutricionista
- `Sobras` -> quantidade total de comida que sobrou em kilos (kg) 
- `Peso Marmitas` -> peso em kilo (kg) de uma marmita
- `Feed Cost` -> custo médio diário em R$ com alimentação para cada animal
- `Consumo` -> consumo total de comida em kilos (kg)
- `consumo_medio` -> consumo médio de comida por animal em kilos (kg)
- `sobras_media` -> quantidade média de sobra de comida (kg) por animal 
- `Sobras (%)` -> percentual de sobras. Calculado dividindo-se a quantidade total de sobras pelo total oferecido
- `DEL` -> dias em lactação
- `Controle Leiteiro` -> produção total de leite em kilos (kg)
- `Producao` -> produção total de leite em kilos (kg)
- `Media_Producao` -> produção média de leite por animal em kilos (kg)
- `Feed Efficiency` -> Eficiência alimentar. Relação entre a energia corrigida presente no leite e consumo de alimento (kg energia corrigida no leite / kg matéria seca)
- `Feed Efficiency Product` -> Eficiencia alimentar produtiva. Relação entre produção de leite e consumo de alimento (kg leite / kg matéria seca)
- `Consumo Dry Matter` -> consumo médio de materia seca para cada animal
- `Total Feed Cost` -> custo total diário em R$ com alimentação para todos os animais
- `Cow Feed Cost` -> custo médio diário em R$ com alimentação para cada animal
- `(%) Desperdicio/Lt` -> percentual de desperdicio por litro 
- `Desperdicio Faturamento` -> receita total ou faturamento não realizado em virtue da sobra de comida existente
- `Desperdicio Faturamento por Vaca` -> receita ou faturamento por vaca não realizado em virtue da sobra de comida existente
- `Receita do Leite` -> receita total proveniente da venda do leite produzido
- `IoFC` -> mede quanto dinheiro sobra da receita do leite depois de pagar a alimentação das vacas
- `IoFC / vaca` -> mede quanto dinheiro sobra da receita do leite depois de pagar a alimentação das vacas
- `Receita do Leite/ vaca` -> receita média por vaca proveniente da venda do leite produzido
- `(%) Feed Cost/Lt` -> porcentagem da receita do leite que está sendo gasta com alimentação por litro de leite produzido
- `Feed Cost/Lt` -> parte da receita do leite que está sendo gasta com alimentação por litro de leite produzido
- `iofc_litro_%` -> porcentagem da receita do leite que corresponde ao lucro por litro de leite produzido
- `IoFC / litro` -> parte do valor recebido do litro do leite que corresponde ao lucro por litro de leite produzido
- `roi` -> retorno sobre investimento
- `vaca_mastite` -> quantidade de vacas com mastite
- `vaca_carencia_mastite` -> quantidade de vacas em carência por mastite
- `temperature` -> temperatura
- `humidity` -> umidade
- `thi` -> indice de temperatura e umidade

## Important disambiguation

- `producao` in the business question usually maps to `k.name_kpi = 'Producao'`
- `consumo medio` maps to `k.name_kpi = 'consumo_medio'`, not `Consumo`
- `custo de alimentação` / `custo alimentacao` maps to `k.name_kpi = 'Feed Cost'`
- `proteina` often maps to `k.name_kpi = 'pro'`
- `gordura` often maps to `k.name_kpi = 'fat'`
- `preco` may refer to `preco_leite` in `measure` or to `atributo = 'preco'` in `dado_complementar`
- `marmita`/`marmitas` in business language maps to `k.name_kpi = 'Marmitas'` (exact case/spelling from dictionary)
- `total feed cost` maps to `k.name_kpi = 'Total Feed Cost'`
- `feed efficiency` maps to `k.name_kpi = 'Feed Efficiency'`
- `cow feed cost` maps to `k.name_kpi = 'Cow Feed Cost'`
- `del` maps to `k.name_kpi = 'DEL'`
- `vaca mastite` maps to `k.name_kpi = 'vaca_mastite'`
- `nota de qualidade` does not map to `kpi`; derive from `measure_event_history.payload->>'quality_score'`
- `recomposição de histórico` / `backfill` does not map to `kpi`; derive from `measure_event_history.payload->>'is_backfill'`
- `indicador complementar` does not map to `kpi`; use `dado_complementar.atributo`

## Anti-deriva (use exact values)

When filtering KPI in SQL, prefer exact `k.name_kpi` values from this dictionary.

Do not use semantic or translated aliases as if they were real `k.name_kpi`, such as:

- `Volume Produzido` (use `Producao`)
- `Ingestão` or `Total Ingestion` (use `Consumo` or `consumo_medio`, depending on question)
- `Faturamento com leite` or `Faturamento Leite` (use `Receita do Leite`)
- `Venda do litro` (use `preco_leite`)
- `Eficiência alimentar` textual form in filter (use `Feed Efficiency`)

## Practical map for this benchmark

- pergunta sobre "volume produzido" -> `k.name_kpi = 'Producao'`
- pergunta sobre "ingestão/consumo total" -> `k.name_kpi = 'Consumo'`
- pergunta sobre "consumo por animal" -> `k.name_kpi = 'consumo_medio'`
- pergunta sobre "faturamento com leite" -> `k.name_kpi = 'Receita do Leite'`
- pergunta sobre "venda do litro/preço do leite" -> `k.name_kpi = 'preco_leite'`

## Selection and output guardrails

- For "mais recente por lote", use per-group recency (`DISTINCT ON (l.id) ... ORDER BY l.id, date DESC`), not global max date.
- For "total", "diferença", or other final metric questions, return the final aggregate metric only (avoid row-level expansion).
- Keep projection order aligned with the requested business output.
- For quality-based ranking/listing, keep context columns (`lote`, `data`, `valor`) plus `nota_qualidade`.
- For complementary history, partition and order by `atributo` + `data_ref` (not `lote_id`).
- Do not force join between `dado_complementar` and `kpi`; they are different semantic namespaces here.
- `nota de qualidade` is a metadata field from event history, not a KPI measurement value.
- `recomposição de histórico` should be interpreted as boolean event metadata (`is_backfill`).

Question-shape hints:

- `média da nota de qualidade ... por lote` -> output shape: `lote`, `media_qualidade`.
- `compare ... nota de qualidade entre produção e DEL` -> output shape: `indicador`, `media_qualidade`.
- `registro mais recente ... por lote ... nota de qualidade` -> output shape: `lote`, `dia/data`, `valor`, `nota_qualidade`.
- `indicador complementar` questions -> output must reference `atributo` (not `lote`).

## Join reminder

For KPI-based analytical questions, use:

```sql
JOIN public.kpi k ON k.id = m.id_kpi_mea
```

and filter with exact `k.name_kpi` values.
