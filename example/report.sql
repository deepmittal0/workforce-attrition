-- Compare departures with department cohort size.
SELECT department,ROUND(100.0*departures/NULLIF(employees,0),1) AS departure_pct
FROM observations
ORDER BY departure_pct DESC;
