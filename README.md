# E-commerce Fulfillment & Inventory Analytics (Power BI)

**Screenshots / walkthrough:** _add after building — see publishing checklist in docs/dashboard_spec.md_

## Overview
An operations analytics project answering a supply-chain question: *which
warehouses and product lines are causing fulfillment delays or partial
shipments, and what is that costing the business?* Built on a proper star
schema — fact and dimension tables, the way data actually lands from a
Fivetran → Snowflake pipeline — rather than one flat report table.

## What's in this repo
- `data/` — star schema: `fact_orders.csv` (8,000 rows) plus `dim_date`,
  `dim_warehouse`, `dim_product`, `dim_customer`
- `sql/01_staging_transformations.sql` — Fivetran-to-Snowflake staging SQL,
  including a data quality check for warehouse fulfillment anomalies
- `docs/star_schema.md` — data model and relationships to build in Power BI
- `docs/dax_measures.md` — full DAX measure specification
- `docs/dashboard_spec.md` — page-by-page dashboard design

## Tech stack
Power BI (visualization, DAX) · SQL / Snowflake syntax (staging) ·
Python/pandas (synthetic data generation) · star-schema data modeling

## Key finding
Fulfillment rate varies meaningfully by warehouse — visible only once
`quantity_shipped` is compared against `quantity_ordered` at the warehouse
level, not from looking at total revenue. See `docs/dashboard_spec.md`.

## Why this project is structured this way
This project is intentionally not a flat-file dashboard. It mirrors a real
BI Assessment + Data Architecture engagement: raw fact/dimension tables →
staging SQL → a modeled star schema → DAX measures → dashboard. That's the
same pipeline-to-dashboard path used in production BI modernization work,
scaled down to a portfolio-sized example.

## Reproducing this project
1. `python3 generate_data.py` to regenerate the data (optional — CSVs are
   already included in `data/`)
2. Import all 5 CSVs into Power BI Desktop
3. Build the model per `docs/star_schema.md`
4. Build measures per `docs/dax_measures.md`
5. Build the dashboard per `docs/dashboard_spec.md`
6. Export screenshots or a short walkthrough video and add them here
