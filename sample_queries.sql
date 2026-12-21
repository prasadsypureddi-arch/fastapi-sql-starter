-- Sample validation & summary queries
SELECT status, COUNT(*) AS total_records
FROM records
GROUP BY status;

SELECT *
FROM records
WHERE status IS NULL OR TRIM(status) = '';
