BEGIN;

-- View 1: base diária de medições (join simples)
CREATE OR REPLACE VIEW public.v_simple_measure_daily AS
SELECT
    m.id AS measure_id,
    f.name AS farm_name,
    l.name AS lote_name,
    k.name_kpi,
    m.date_record,
    m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea;

-- View 2: último valor por lote e KPI (recência simples)
CREATE OR REPLACE VIEW public.v_simple_latest_kpi_by_lote AS
SELECT DISTINCT ON (f.name, l.name, k.name_kpi)
    f.name AS farm_name,
    l.name AS lote_name,
    k.name_kpi,
    m.date_record,
    m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
ORDER BY f.name, l.name, k.name_kpi, m.date_record DESC;

COMMIT;
