# Relatório Estatístico - ASAS 2026 (Agentic NL2SQL)

Este relatório foi gerado automaticamente a partir dos dados de execução (evaluation_report.json) reais do diretório `predictions/`.

## Estatísticas Descritivas (Acurácia de Execução - EX)
- **Agent Workflow:** 65.0% exatidão (13/20 corretas)
- **Few-Shot Prompting:** 30.0% exatidão (6/20 corretas)
- **Zero-Shot Prompting:** 5.0% exatidão (1/20 corretas)

## Inferência Estatística (Agent vs. Few-Shot)
Uma análise de teste t pareado (`scipy.stats.ttest_rel`) foi conduzida para comparar os dois principais métodos por cada uma das 20 tasks (`pg_001` a `pg_020`).

- **Teste t pareado (t-statistic):** 2.3333
- **P-valor (P-value):** 0.0308

### Interpretação da Significância (P < 0.05)
O p-valor é **menor que 0.05** (P < 0.05). **Isso confirma o relato presente no abstract**. Há evidência estatística de que o modo Agent é significativamente superior ao Few-shot.

### Intervalo de Confiança Clássico (95%)
- **Diferença Média (Agent - Few-Shot):** 35.0 pontos percentuais
- **Intervalo de 95% para a diferença:** [3.6%, 66.4%]

Isso atende ao requisito das recomendações do evento ASAS 2026 (reportar diferença média e intervalos de confiança).
