BEGIN;

CREATE OR REPLACE VIEW public.v_measure_kpi AS
SELECT
    m.id AS measure_id,
    m.date_record,
    m.value,
    m.farm_id,
    m.lote_id,
    k.id AS kpi_id,
    k.name_kpi,
    k.type_kpi,
    k.type_measure
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea;

CREATE OR REPLACE VIEW public.v_measure_lote AS
SELECT
    m.id AS measure_id,
    m.date_record,
    m.value,
    m.farm_id,
    l.id AS lote_id,
    l.name AS lote_name,
    l.type AS lote_type
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id;

COMMIT;
