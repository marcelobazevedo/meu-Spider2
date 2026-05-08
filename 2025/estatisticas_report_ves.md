# Relatório Estatístico - VES (ASAS 2026)

## Estatísticas Descritivas (Valid Efficiency Score - VES)
- **Agent Workflow:** 68.26% de média de eficiência (VES)
- **Few-Shot Prompting:** 44.11% de média de eficiência (VES)

## Inferência Estatística (Agent vs. Few-Shot usando VES)
Análise de teste t pareado (`scipy.stats.ttest_rel`) baseada na métrica contínua de Eficiência Validada.

- **Teste t pareado (t-statistic):** 1.5149
- **P-valor (P-value):** 0.1463

### Interpretação
Ainda assim o p-valor continua **maior que 0.05**. O número N=20 foi muito pequeno para provar significância mesmo utilizando a dispersão do espaço de distribuição contínua da métrica VES.

### Intervalos de Confiança (95%)
- **Diferença Média de VES (Agent - Few-Shot):** 24.14 pontos
- **Intervalo (95%):** [-9.21%, 57.50%]
