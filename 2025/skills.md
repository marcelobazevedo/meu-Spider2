# Ajustes do Abstract para o Evento (ASAS 2026)

## Observações principais

- O abstract atual está tecnicamente bom, mas está com linguagem e ênfase mais próximas de computação do que do público típico de ciências animais.
- Pelas anotações em `doc.txt`, o evento espera:
  - resultado com confiança estatística;
  - aplicação de teste t;
  - critério de significância com `P < 0.05`;
  - tom objetivo, sem defesa promocional da técnica;
  - comunicação adequada para público não técnico em computação.
- Portanto, o texto deve manter a contribuição metodológica, mas com foco em impacto prático para tomada de decisão em produção leiteira.

## Plano de ajuste (sem perder o conteúdo científico)

### 1) Reenquadrar objetivo para o público do evento

- Trocar foco de “arquitetura agentic” para “apoio à decisão na produção leiteira”.
- Reduzir termos técnicos de engenharia (`LangGraph`, `schema linking`, etc.) e manter apenas o essencial para compreensão metodológica.

### 2) Reescrever método em linguagem de ciências animais

- Descrever as abordagens comparadas (`zero-shot`, `few-shot`, `agent`) como estratégias de inferência.
- Explicitar:
  - unidade de análise (tasks);
  - variável-resposta principal (ex.: execution accuracy);
  - desenho de comparação entre abordagens.

### 3) Incluir estatística inferencial exigida

- Aplicar **teste t pareado** (`scipy.stats.ttest_rel`) nas comparações entre abordagens.
- Reportar:
  - valor de `p`;
  - interpretação com o critério `P < 0.05`;
  - medida de confiança (ex.: intervalo de confiança ou diferença média com sinal).

### 4) Ajustar tom científico

- Remover frases que “defendem” a técnica.
- Usar linguagem objetiva e observacional, por exemplo:
  - “observou-se”,
  - “foi superior/inferior”,
  - “diferença significativa/não significativa”.

### 5) Reorganizar resultados

- Priorizar a métrica principal (EX) na narrativa.
- Apresentar SR, Levenshtein e VES como suporte interpretativo, sem transformar o abstract em relatório técnico de engenharia.

### 6) Refinar conclusão para aplicação prática

- Concluir em termos de utilidade para decisão no contexto da fazenda.
- Declarar limitação de escopo (20 tasks, um contexto de dados) sem extrapolar generalização.

### 7) Checklist final de submissão

- Verificar limite de palavras e formato exigido pelo evento.
- Garantir consistência entre texto, tabela e figura.
- Revisar inglês para clareza ao público de produção animal.

## Resultado esperado após os ajustes

- Abstract metodologicamente defensável para o evento.
- Estatística alinhada às exigências (`teste t`, `P < 0.05`).
- Texto mais objetivo, aplicável e aderente ao público-alvo.
