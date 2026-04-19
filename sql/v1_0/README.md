# PostgreSQL Schema/Seed v1.0

Esta pasta fixa a definição de banco para o benchmark `v1.0`.

Ordem de aplicação:

1. `001_base_schema_seed.sql` (schema + seed base)
2. `002_phase2_extensions.sql` (`jsonb`, histórico e views)

Também é possível aplicar tudo via `apply_v1_0.sql`.
