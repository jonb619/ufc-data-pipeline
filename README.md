# ufc-data-pipeline

# UFC Data Pipeline

An ETL pipeline that ingests raw historical UFC fight data up to early 2026. Cleans and transforms it into a normalized relational schema, loads it into a MySQL database, first containerized locally, then migrated to AWS RDS for cloud hosting. Then used to discover insights from an interactive Tableau dashboard.


## Process

1. **Extract** — raw CSV data (fighters, fights, events, rankings, weight classes) ingested as-is.
2. **Transform** — data cleaned and feature-engineered into a normalized relational structure across 5 related tables. (Events, Weight Class, Fights, Fighters, and Rankings).
3. **Load** — transformed data loaded into MySQL using idempotent logic (natural-key comparison) so re-running the pipeline never creates duplicate rows.
4. **Host** — database containerized locally with Docker for development, then migrated to AWS RDS (MySQL) for persistent cloud hosting.
5. **Visualize** — Tableau Public dashboard connects to exported views of the data to answer specific hypotheses about the sport.

## Tech Stack

Python (pandas, SQLAlchemy), MySQL, Docker, AWS RDS, Tableau Public

## Dashboard

[https://public.tableau.com/app/profile/jonathan.barrientos.arriaza/viz/UFCDataPiplineDashboard/Dashboard1?publish=yes]

The dashboard answers three questions:
- Has fight activity by weight class increased over time?
- Which fighters/weight classes show the most title-reign dominance?
- Does finish method (decision vs. finish) vary by weight class?
