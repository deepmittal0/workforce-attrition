# Workforce Attrition & Headcount Analytics

Portfolio project using synthetic employee data. It profiles headcount, data quality, and attrition by department.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```
Outputs: `reports/summary.json` and `reports/department_attrition.csv`.

All records are synthetic; figures are illustrative, not claims about a real employer.

## Worked example

Compare departures with department cohort size. Run the example from the repository root using Python 3. It uses the standard library and opens an in-memory database.

```sh
python example/run.py
```

### Expected output

```text
department | departure_pct
Support | 16.7
Sales | 10.0
```

Change the synthetic observations in [fixture.sql](example/fixture.sql), then rerun to see how the result changes. The calculation and ordering are in [report.sql](example/report.sql).

[Watch the illustrated example (MP4)](example/walkthrough.mp4)
