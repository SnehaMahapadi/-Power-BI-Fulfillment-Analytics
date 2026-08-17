# DAX Measures to Build

Create these as explicit measures (not calculated columns) in a dedicated
"_Measures" table for clean organization — a small habit that signals
model hygiene to anyone reviewing the file.

```DAX
Total Revenue =
SUM ( fact_orders[revenue] )

Total Fulfillment Cost =
SUM ( fact_orders[fulfillment_cost] )

Gross Contribution =
SUM ( fact_orders[gross_contribution] )

Fulfillment Rate % =
DIVIDE (
    SUM ( fact_orders[quantity_shipped] ),
    SUM ( fact_orders[quantity_ordered] )
)

Avg Order-to-Ship Days =
AVERAGE ( fact_orders[order_to_ship_days] )

Partial Fulfillment Orders =
CALCULATE (
    COUNTROWS ( fact_orders ),
    fact_orders[is_partial_fulfillment] = TRUE
)

Partial Fulfillment Rate % =
DIVIDE (
    [Partial Fulfillment Orders],
    COUNTROWS ( fact_orders )
)

Revenue YoY % =
VAR CurrentRevenue = [Total Revenue]
VAR PriorRevenue =
    CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )
RETURN
    DIVIDE ( CurrentRevenue - PriorRevenue, PriorRevenue )

Warehouse Fulfillment Rank =
RANKX (
    ALL ( dim_warehouse[warehouse_name] ),
    [Fulfillment Rate %],
    ,
    ASC
)
```

## Notes
- `dim_date` needs to be marked as a Date table (Model view → dim_date →
  "Mark as date table") for `SAMEPERIODLASTYEAR` to work correctly.
- `Warehouse Fulfillment Rank` is the measure that powers the "which
  warehouse is underperforming" visual — this is the insight worth leading
  with in a portfolio writeup, same as the discount/margin finding in the
  Tableau project.
