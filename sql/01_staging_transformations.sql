-- ============================================================
-- E-commerce Fulfillment & Inventory Analytics — Staging
-- Target: Snowflake, tables landed by Fivetran into RAW schema
-- ============================================================

-- Fact table: clean and add derived fulfillment metrics
CREATE OR REPLACE TABLE staging.stg_fact_orders AS
SELECT
    order_id,
    date_key,
    warehouse_key,
    product_key,
    customer_key,
    quantity_ordered,
    quantity_shipped,
    ROUND(quantity_shipped / NULLIF(quantity_ordered, 0), 4)   AS fulfillment_rate,
    order_to_ship_days,
    revenue,
    fulfillment_cost,
    ROUND(revenue - fulfillment_cost, 2)                        AS gross_contribution,
    CASE
        WHEN quantity_shipped < quantity_ordered THEN TRUE
        ELSE FALSE
    END                                                          AS is_partial_fulfillment
FROM raw.fact_orders
WHERE quantity_ordered > 0;

-- Dimension pass-throughs with light standardization
CREATE OR REPLACE TABLE staging.stg_dim_warehouse AS
SELECT
    warehouse_key,
    INITCAP(warehouse_name)  AS warehouse_name,
    INITCAP(region)          AS region,
    INITCAP(country)         AS country,
    capacity_units
FROM raw.dim_warehouse;

CREATE OR REPLACE TABLE staging.stg_dim_product AS
SELECT
    product_key,
    product_name,
    product_line,
    product_subcategory,
    unit_cost,
    unit_price,
    ROUND((unit_price - unit_cost) / NULLIF(unit_price, 0), 4) AS list_margin_pct
FROM raw.dim_product;

-- Data quality check: flag warehouses with abnormally low fulfillment,
-- which is exactly the kind of thing a BI Assessment would surface
-- before it reaches a client's dashboard as "unexplained" numbers.
SELECT
    w.warehouse_name,
    ROUND(AVG(f.fulfillment_rate), 4) AS avg_fulfillment_rate,
    COUNT(*)                          AS order_count
FROM staging.stg_fact_orders f
JOIN staging.stg_dim_warehouse w ON f.warehouse_key = w.warehouse_key
GROUP BY 1
ORDER BY 2 ASC;
