# KPI Dictionary

This is a light business dictionary for grounding language to the real `kpi.name_kpi` values.

## Direct mappings

- `fat` -> gordura do leite
- `pro` -> proteina do leite
- `preco_leite` -> preco do leite
- `Animais` -> quantidade de animais
- `Marmitas` -> marmitas
- `Sobras` -> sobras
- `Peso Marmitas` -> peso das marmitas
- `Feed Cost` -> custo de alimentacao
- `Consumo` -> consumo total
- `consumo_medio` -> consumo medio
- `sobras_media` -> sobra media
- `Sobras (%)` -> percentual de sobras
- `DEL` -> dias em lactacao
- `Controle Leiteiro` -> controle leiteiro
- `Producao` -> producao
- `Media_Producao` -> media de producao
- `Feed Efficiency` -> eficiencia alimentar
- `Feed Efficiency Product` -> eficiencia alimentar produtiva
- `Consumo Dry Matter` -> consumo de materia seca
- `Total Feed Cost` -> custo total de alimentacao
- `Cow Feed Cost` -> custo por vaca
- `(%) Desperdicio/Lt` -> percentual de desperdicio por litro
- `Desperdicio Faturamento` -> desperdicio de faturamento
- `Desperdicio Faturamento por Vaca` -> desperdicio de faturamento por vaca
- `Receita do Leite` -> receita do leite
- `IoFC` -> income over feed cost
- `IoFC / vaca` -> IOFC por vaca
- `Receita do Leite/ vaca` -> receita do leite por vaca
- `(%) Feed Cost/Lt` -> percentual do feed cost por litro
- `Feed Cost/Lt` -> feed cost por litro
- `iofc_litro_%` -> percentual de iofc por litro
- `IoFC / litro` -> IOFC por litro
- `roi` -> retorno sobre investimento
- `vaca_mastite` -> vacas com mastite
- `vaca_carencia_mastite` -> vacas em carencia por mastite
- `temperature` -> temperatura
- `humidity` -> umidade
- `thi` -> indice temperatura-umidade

## Important disambiguation

- `producao` in the business question usually maps to `k.name_kpi = 'Producao'`
- `consumo medio` maps to `k.name_kpi = 'consumo_medio'`, not `Consumo`
- `proteina` often maps to `k.name_kpi = 'pro'`
- `gordura` often maps to `k.name_kpi = 'fat'`
- `preco` may refer to `preco_leite` in `measure` or to `atributo = 'preco'` in `dado_complementar`

## Join reminder

For KPI-based analytical questions, use:

```sql
JOIN public.kpi k ON k.id = m.id_kpi_mea
```

and filter with exact `k.name_kpi` values.
