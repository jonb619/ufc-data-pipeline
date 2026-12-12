# ufc-data-pipeline

# UFC Data Pipeline

An ETL pipeline that ingests historical UFC fight data up to early 2026. Cleans and transforms it into a normalized relational schema, loads it into a MySQL database, first containerized locally, then migrated to AWS RDS for cloud hosting. Then used to discover insights from an interactive Tableau dashboard.


## Process

1. **Extract** — CSV data (3 Kaggle CSV's) (fighters, fights, events, rankings, weight classes) ingested as-is.
2. **Transform** — data cleaned and feature-engineered into a normalized relational structure across 5 related tables. (Events, Weight Class, Fights, Fighters, and Rankings).
3. **Load** — transformed data loaded into MySQL using idempotent logic (natural-key comparison) so re-running the pipeline never creates duplicate rows.
4. **Host** — database containerized locally with Docker for development, then migrated to AWS RDS (MySQL) for persistent cloud hosting.
5. **Visualize** — Tableau Public dashboard connects to exported views of the data to answer specific hypotheses about the sport.

## Tools Used

Python (pandas, SQLAlchemy), MySQL, Docker, AWS RDS, Tableau Public

## Dashboard

https://public.tableau.com/app/profile/jonathan.barrientos.arriaza/viz/UFCDataPiplineDashboard/Dashboard1?publish=yes

The dashboard answers three questions:
- Has fight activity by weight class increased over time?
- Which fighters/weight classes show the most title-reign dominance?
- Does finish method (decision vs. finish) vary by weight class?

Kaggle datasets used:
- [UFC Datasets 1994-2025](https://www.kaggle.com/datasets/neelagiriaditya/ufc-datasets-1994-2025) by neelagiriaditya — licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [Ultimate UFC Dataset](https://www.kaggle.com/datasets/mdabbert/ultimate-ufc-dataset) by mdabbert (ufc-master.csv, upcoming.csv) — licensed under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)

The data was cleaned, transformed, and restructured into a normalized relational schema as part of this project.
