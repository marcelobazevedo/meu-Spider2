BEGIN;

-- ============================================================
-- v_syn_simple_measure_daily (SIMPLES)
-- ------------------------------------------------------------
-- Objetivo:
--   Expor medições diárias com joins básicos já resolvidos.
--
-- Uso típico na geração sintética:
--   Perguntas diretas de filtro por fazenda/lote/KPI/data.
--
-- Granularidade:
--   1 linha por medição.
-- ============================================================
CREATE OR REPLACE VIEW public.v_syn_simple_measure_daily AS
SELECT
    f.name AS farm_name,
    l.name AS lote_name,
    k.name_kpi,
    m.date_record,
    ROUND(m.value::numeric, 4) AS value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
ORDER BY m.date_record, f.name, l.name, k.name_kpi;

-- ============================================================
-- v_syn_simple_complementar_daily (SIMPLES)
-- ------------------------------------------------------------
-- Objetivo:
--   Expor dados complementares no formato mais direto possível.
--
-- Uso típico na geração sintética:
--   Perguntas de atributo, data de referência e valor.
--
-- Granularidade:
--   1 linha por registro de dado_complementar.
-- ============================================================
CREATE OR REPLACE VIEW public.v_syn_simple_complementar_daily AS
SELECT
    d.atributo,
    d.data_ref,
    ROUND(d.value::numeric, 4) AS value
FROM public.dado_complementar d
ORDER BY d.data_ref, d.atributo;

-- ============================================================
-- v_syn_latest_kpi_by_lote
-- ------------------------------------------------------------
-- Objetivo:
--   Trazer o valor mais recente de cada KPI por lote/fazenda.
--
-- Uso típico na geração sintética:
--   Perguntas de "mais recente por lote" e "qual o último valor".
--
-- Granularidade:
--   1 linha por (farm, lote, kpi).
-- ============================================================
CREATE OR REPLACE VIEW public.v_syn_latest_kpi_by_lote AS
SELECT DISTINCT ON (f.id, l.id, k.id)
    f.name AS farm_name,
    l.name AS lote_name,
    k.name_kpi,
    m.date_record,
    ROUND(m.value::numeric, 4) AS value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
ORDER BY f.id, l.id, k.id, m.date_record DESC;

-- ============================================================
-- v_syn_monthly_kpi_by_lote
-- ------------------------------------------------------------
-- Objetivo:
--   Agregar KPI por mês, lote e fazenda.
--
-- Uso típico na geração sintética:
--   Perguntas de soma/média mensal por lote ou por KPI.
--
-- Granularidade:
--   1 linha por (farm, lote, kpi, mês).
-- ============================================================
CREATE OR REPLACE VIEW public.v_syn_monthly_kpi_by_lote AS
SELECT
    f.name AS farm_name,
    l.name AS lote_name,
    k.name_kpi,
    DATE_TRUNC('month', m.date_record)::date AS month_start,
    ROUND(AVG(m.value)::numeric, 4) AS avg_value,
    ROUND(SUM(m.value)::numeric, 4) AS sum_value,
    COUNT(*)::integer AS obs_count
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY
    f.name,
    l.name,
    k.name_kpi,
    DATE_TRUNC('month', m.date_record)::date;

-- ============================================================
-- v_syn_top_values_kpi
-- ------------------------------------------------------------
-- Objetivo:
--   Disponibilizar ranking de maiores valores por mês/fazenda/KPI.
--
-- Uso típico na geração sintética:
--   Perguntas de top-N (ex.: top 3 maiores valores no mês X).
--
-- Granularidade:
--   Linha por medição, com coluna de ranking calculada.
-- ============================================================
CREATE OR REPLACE VIEW public.v_syn_top_values_kpi AS
SELECT
    f.name AS farm_name,
    l.name AS lote_name,
    k.name_kpi,
    m.date_record,
    ROUND(m.value::numeric, 4) AS value,
    DATE_TRUNC('month', m.date_record)::date AS month_start,
    ROW_NUMBER() OVER (
        PARTITION BY f.id, k.id, DATE_TRUNC('month', m.date_record)
        ORDER BY m.value DESC, m.date_record DESC
    ) AS rank_in_farm_kpi_month
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea;

-- ============================================================
-- v_syn_quality_enriched
-- ------------------------------------------------------------
-- Objetivo:
--   Expor medidas com metadados de qualidade já enriquecidos.
--
-- Uso típico na geração sintética:
--   Perguntas sobre quality_score e/ou is_backfill por lote/KPI.
--
-- Granularidade:
--   Linha por medição (equivalente à view enriquecida base).
-- ============================================================
CREATE OR REPLACE VIEW public.v_syn_quality_enriched AS
SELECT
    f.name AS farm_name,
    l.name AS lote_name,
    k.name_kpi,
    v.date_record,
    ROUND(v.value::numeric, 4) AS value,
    ROUND(v.quality_score::numeric, 4) AS quality_score,
    v.is_backfill
FROM public.v_measure_enriched v
JOIN public.farm f ON f.id = v.farm_id
JOIN public.lote l ON l.id = v.lote_id
JOIN public.kpi k ON k.id = v.id_kpi_mea;

COMMIT;
