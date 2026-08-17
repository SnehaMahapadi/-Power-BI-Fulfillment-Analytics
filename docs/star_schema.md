# Data Model — Star Schema

This project uses a proper star schema instead of one flat file, matching
how data actually lands from Fivetran into Snowflake before Power BI
connects to it. Import all five CSVs into Power BI and build these
relationships in Model view.

```
                    dim_date
                        |
                        | date_key
                        |
dim_warehouse --- fact_orders --- dim_product
 warehouse_key    (order_id,       product_key
                    date_key,
                    warehouse_key,
                    product_key,
                    customer_key,
                    quantity_ordered,
                    quantity_shipped,
                    order_to_ship_days,
                    revenue,
                    fulfillment_cost)
                        |
                        | customer_key
                        |
                  dim_customer
```

## Relationships to build in Power BI (Model view)
| From | To | Cardinality | Cross-filter |
|---|---|---|---|
| fact_orders[date_key] | dim_date[date_key] | Many-to-one | Single |
| fact_orders[warehouse_key] | dim_warehouse[warehouse_key] | Many-to-one | Single |
| fact_orders[product_key] | dim_product[product_key] | Many-to-one | Single |
| fact_orders[customer_key] | dim_customer[customer_key] | Many-to-one | Single |

## Why a star schema instead of one CSV
- Matches how the data actually arrives from a Fivetran→Snowflake pipeline
- Keeps the model fast — Power BI's engine is optimized for star schemas
- Lets you write cleaner DAX (measures reference the fact table; filters
  come from the dimension tables)
- This structure is exactly what a BI Assessment would recommend a client
  move toward if they're currently working off flat exports

## Tables
- `fact_orders.csv` — 8,000 rows, one row per order line
- `dim_date.csv` — full calendar, 2023-2025
- `dim_warehouse.csv` — 5 warehouses across 3 regions
- `dim_product.csv` — 80 SKUs across 3 product lines
- `dim_customer.csv` — 400 customers across 3 segments
