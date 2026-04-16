SELECT MIN(date_record) AS first_date, MAX(date_record) AS last_date, COUNT(DISTINCT date_record) AS distinct_dates FROM public.measure;
