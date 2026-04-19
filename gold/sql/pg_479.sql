SELECT COUNT(*) AS backfill_events FROM public.measure_event_history meh WHERE COALESCE((meh.payload->>'is_backfill')::boolean, false) = true;
