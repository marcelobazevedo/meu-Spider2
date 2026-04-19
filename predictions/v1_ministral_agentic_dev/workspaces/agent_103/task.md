# agent_103

## Question
Execute um fluxo em etapas para Feed Cost do Lote B: 1) explore a view mensal para janeiro e fevereiro de 2026; 2) transforme em delta absoluto (fev - jan); 3) valide qualidade média (>= 0.95) na view enriquecida; 4) grave final_answer.json com metric, lote_name, january_value, february_value, delta_value e quality_gate.

## Expected Artifact
final_answer.json

## Relevant Tables
v_lote_kpi_monthly, v_measure_enriched, lote, kpi

## Available Docs
- docs/schema_reference.md
- docs/kpi_dictionary.md
- docs/prompt_contract.md