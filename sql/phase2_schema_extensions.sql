BEGIN;

CREATE TABLE IF NOT EXISTS public.agent_knowledge (
    id serial PRIMARY KEY,
    task_id text,
    db_fingerprint text NOT NULL,
    db_name text,
    schema_name text NOT NULL DEFAULT 'public',
    source_id text,
    key text,
    value text,
    category text,
    created_at timestamp DEFAULT now()
);

CREATE UNIQUE INDEX IF NOT EXISTS agent_knowledge_db_key_unique
    ON public.agent_knowledge (db_fingerprint, key);

CREATE INDEX IF NOT EXISTS agent_knowledge_db_category_idx
    ON public.agent_knowledge (db_fingerprint, category, created_at DESC);

CREATE TABLE IF NOT EXISTS public.agent_db_catalog (
    id serial PRIMARY KEY,
    db_fingerprint text NOT NULL,
    db_name text,
    schema_name text NOT NULL DEFAULT 'public',
    source_id text,
    table_name text NOT NULL,
    schema_csv text NOT NULL,
    sample_csv text,
    updated_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE (db_fingerprint, schema_name, table_name)
);

CREATE INDEX IF NOT EXISTS agent_db_catalog_lookup_idx
    ON public.agent_db_catalog (db_fingerprint, schema_name, updated_at DESC);

CREATE TABLE IF NOT EXISTS public.lote_profile (
    lote_id integer PRIMARY KEY REFERENCES public.lote(id) ON DELETE CASCADE,
    profile jsonb NOT NULL DEFAULT '{}'::jsonb,
    updated_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS public.measure_event_history (
    id bigserial PRIMARY KEY,
    measure_id integer NOT NULL REFERENCES public.measure(id) ON DELETE CASCADE,
    event_type text NOT NULL,
    event_at timestamptz NOT NULL DEFAULT now(),
    payload jsonb NOT NULL DEFAULT '{}'::jsonb
);

CREATE UNIQUE INDEX IF NOT EXISTS measure_event_history_measure_event_unique
    ON public.measure_event_history (measure_id, event_type);

CREATE INDEX IF NOT EXISTS measure_event_history_payload_gin
    ON public.measure_event_history USING gin (payload);

CREATE INDEX IF NOT EXISTS lote_profile_profile_gin
    ON public.lote_profile USING gin (profile);

INSERT INTO public.lote_profile (lote_id, profile, updated_at)
SELECT
    l.id,
    jsonb_build_object(
        'region',
        CASE
            WHEN l.name IN ('Lote A', 'Lote B') THEN 'north'
            WHEN l.name IN ('Lote C', 'Lote D') THEN 'south'
            ELSE 'central'
        END,
        'capacity_band',
        CASE
            WHEN l.id <= 30 THEN 'small'
            WHEN l.id <= 60 THEN 'medium'
            ELSE 'large'
        END,
        'feeding_strategy',
        CASE
            WHEN l.name IN ('Lote A', 'Lote C', 'Lote E') THEN 'intensive'
            ELSE 'balanced'
        END,
        'risk_flags',
        CASE
            WHEN l.name IN ('Lote D', 'Lote E') THEN jsonb_build_array('mastite', 'quality_watch')
            WHEN l.name IN ('Lote A') THEN jsonb_build_array('cost_watch')
            ELSE jsonb_build_array('normal')
        END,
        'notes',
        format('Profile generated locally for %s', l.name)
    ),
    now()
FROM public.lote l
ON CONFLICT (lote_id) DO UPDATE
SET profile = EXCLUDED.profile,
    updated_at = now();

INSERT INTO public.measure_event_history (measure_id, event_type, event_at, payload)
SELECT
    m.id,
    'ingested' AS event_type,
    (m.date_record::timestamp + interval '06 hours') AS event_at,
    jsonb_build_object(
        'source', 'sensor',
        'quality_score', ROUND((0.92 + ((m.id % 7)::numeric * 0.01))::numeric, 4),
        'is_backfill', (m.id % 11 = 0),
        'tags', jsonb_build_array(k.name_kpi, l.name)
    ) AS payload
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
JOIN public.lote l ON l.id = m.lote_id
WHERE m.id IN (
    SELECT id
    FROM public.measure
    WHERE date_record >= DATE '2026-01-01' AND date_record < DATE '2026-03-01'
    ORDER BY id DESC
    LIMIT 6000
)
ON CONFLICT (measure_id, event_type) DO NOTHING;

CREATE OR REPLACE VIEW public.v_measure_enriched AS
SELECT
    m.id AS measure_id,
    m.id_kpi_mea,
    m.lote_id,
    m.farm_id,
    m.date_record,
    ROUND(m.value::numeric, 4) AS value,
    lp.profile->>'region' AS region,
    lp.profile->>'capacity_band' AS capacity_band,
    ROUND(COALESCE((eh.payload->>'quality_score')::numeric, 1)::numeric, 4) AS quality_score,
    COALESCE((eh.payload->>'is_backfill')::boolean, false) AS is_backfill
FROM public.measure m
LEFT JOIN public.lote_profile lp ON lp.lote_id = m.lote_id
LEFT JOIN LATERAL (
    SELECT payload
    FROM public.measure_event_history meh
    WHERE meh.measure_id = m.id
      AND meh.event_type = 'ingested'
    ORDER BY meh.event_at DESC
    LIMIT 1
) eh ON true;

CREATE OR REPLACE VIEW public.v_lote_kpi_monthly AS
SELECT
    l.name AS lote_name,
    k.name_kpi,
    DATE_TRUNC('month', m.date_record)::date AS month_start,
    ROUND(AVG(m.value)::numeric, 4) AS avg_value,
    ROUND(SUM(m.value)::numeric, 4) AS sum_value,
    ROUND(MIN(m.value)::numeric, 4) AS min_value,
    ROUND(MAX(m.value)::numeric, 4) AS max_value,
    COUNT(*)::integer AS obs_count,
    ROUND(AVG(COALESCE((eh.payload->>'quality_score')::numeric, 1))::numeric, 4) AS avg_quality_score
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
LEFT JOIN LATERAL (
    SELECT payload
    FROM public.measure_event_history meh
    WHERE meh.measure_id = m.id
      AND meh.event_type = 'ingested'
    ORDER BY meh.event_at DESC
    LIMIT 1
) eh ON true
GROUP BY l.name, k.name_kpi, DATE_TRUNC('month', m.date_record)::date;

COMMIT;
