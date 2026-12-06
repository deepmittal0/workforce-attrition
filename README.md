# Workforce Attrition & Headcount Analytics

![Project illustration](assets/project-illustration.jpg)

A Python portfolio project for exploring workforce headcount, data quality and attrition using synthetic employee records.

## Problem
Raw employee extracts can hide differences in departure rates across departments. Compare departures relative to cohort size rather than using departure counts alone.

## Solution

```mermaid
flowchart LR
 A[Synthetic employee data] --> B[Data profiling]
 B --> C[Department aggregation]
 C --> D[Attrition summary]
 C --> E[Department CSV]
```

## Quick start
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```

## Outputs

- `reports/summary.json`: workforce summary.
- `reports/department_attrition.csv`: department-level attrition analysis.

## Design and limitations
Department comparisons should account for cohort size. Attrition is descriptive, not causal; the analysis is not intended for individual employee decisions. All records are synthetic. Tenure-band analysis and additional automated tests are future enhancements.
