# Checklist Anti-Cola (Benchmark Text-to-SQL)

Este checklist define critérios mínimos para manter o benchmark metodologicamente defensável.

## Regras obrigatórias

- Gold isolado: `gold_sql` e `gold/*.csv` são usados apenas na avaliação final.
- Sem regra por task: proibido condicionar comportamento por `task_id` (`pg_00x`).
- Few-shot não idêntico: exemplos não podem reproduzir perguntas/tasks ativas.
- Sem vazamento de resposta: contexto não pode conter resposta final esperada das tasks.
- Prompt genérico: regras por intenção (agregação, recência, top-N), nunca por pergunta específica.
- Mapeamento de domínio permitido: dicionário com KPIs reais é permitido; mapeamento para resposta final não.
- Sem fallback enganoso: bloquear consultas genéricas (`SELECT * ... LIMIT ...`) como resposta válida.
- Predição sem views: SQL gerado deve usar apenas tabelas base.
- Rastreabilidade: registrar quais arquivos de contexto participaram da rodada.
- Teste de robustez: validar em múltiplos conjuntos (ex.: 20 e 30 tasks) para reduzir overfit.

## Sinais de alerta (possível cola)

- Melhora forte só em um conjunto específico, com queda no outro.
- Exemplos few-shot muito parecidos lexicalmente com as tasks ativas.
- Regras “escondidas” para casos específicos (task por task).
- Uso de artefatos de `gold` durante geração/repair.

## Critério prático de aprovação

Uma mudança pode ser aprovada quando:

1. Não viola nenhuma regra obrigatória acima.
2. Melhora (ou mantém) EX/EX value em mais de um conjunto de tasks.
3. Não introduz regras específicas por pergunta/task.
4. Permanece explicável por schema + contexto de domínio + contrato genérico.
