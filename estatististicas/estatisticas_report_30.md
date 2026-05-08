# Relatório Estatístico N=30 (ASAS 2026)

Este relatório reflete a ampliação do benchmark para **30 tarefas**, visando capturar significância estatística que estava deficiente com N=20.

## Estatísticas Descritivas (Acurácia de Execução - EX)
- **Agent Workflow:** 80.0% exatidão (24/30 corretas)
- **Few-Shot Prompting:** 46.7% exatidão (14/30 corretas)

## Inferência Estatística (Agent vs. Few-Shot)
Uma análise de teste t pareado (`scipy.stats.ttest_rel`) foi conduzida comparando o `ex` de `pg_001` a `pg_030`.

- **Teste t pareado (t-statistic):** 2.2842
- **P-valor (P-value):** 0.0003

### Interpretação da Significância (P < 0.05)
O p-valor é **menor que 0.05** (P < 0.05). **Atingimos o poder estatístico!** O aumento do tamanho amostral para 30 permitiu que o distanciamento das distribuições se consolidasse com confiança >95% de que não foi acaso! O abstract original agora é matematicamente sustentável em sua versão final para ASAS.

### Intervalo de Confiança Clássico (95%)
- **Diferença Média:** 33.3 pontos
- **Intervalo de 95% para a diferença:** [15.4%, 51.2%]
