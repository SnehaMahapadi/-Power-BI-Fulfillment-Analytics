# Dashboard Spec — E-commerce Fulfillment & Inventory Analytics

## Business question
"Which warehouses and product lines are causing fulfillment delays or
partial shipments, and what is that costing us?" — an operations-focused
question, distinct from the sales/discount angle in the Tableau project,
to show range across use cases.

## Audience
VP of Operations / Supply Chain Manager at a mid-market e-commerce retailer.

## Data source
Star schema in `data/` — see `docs/star_schema.md` for relationships.
Build all DAX measures in `docs/dax_measures.md` before building visuals.

## Page 1: Fulfillment Overview
- Card visuals: Total Revenue, Fulfillment Rate %, Avg Order-to-Ship Days,
  Partial Fulfillment Rate %
- Line chart: Fulfillment Rate % by month
- Bar chart: Fulfillment Rate % by warehouse (using Warehouse Fulfillment
  Rank to sort, lowest first — surfaces the problem warehouse immediately)
- Slicers: Year, Region

## Page 2: Product Line Deep-Dive
- Matrix visual: Product Line × Subcategory, showing Total Revenue and
  Gross Contribution
- Bar chart: Partial Fulfillment Rate % by product line
- Scatter: Avg Order-to-Ship Days vs. Fulfillment Cost, one dot per SKU,
  sized by revenue

## Page 3: Warehouse Detail
- Table: Warehouse, Region, Fulfillment Rate %, Avg Order-to-Ship Days,
  Order Count — sortable, this is the "operational" page a client would
  actually use in a weekly review
- Map visual (if using warehouse lat/long — optional extension): warehouses
  colored by fulfillment performance

## Interactivity
- Cross-filtering enabled between all visuals on a page
- Drill-through from Page 1's warehouse bar chart to Page 3's detail table

## What this project is meant to demonstrate
- Real star-schema modeling, not a flat-file report
- DAX beyond SUM/AVERAGE — time intelligence, RANKX, conditional measures
- An operations-focused use case (fulfillment), complementing the
  sales-focused Tableau project — together they cover both sides of a
  typical BI Assessment engagement

## Publishing checklist
- [ ] Import all 5 CSVs into Power BI Desktop
- [ ] Build relationships per `docs/star_schema.md`
- [ ] Mark dim_date as a date table
- [ ] Build measures per `docs/dax_measures.md`
- [ ] Build the 3 pages per the spec above
- [ ] Export a PDF or take screenshots (Power BI doesn't have a free public
  hosting option like Tableau Public — screenshots + a short Loom/YouTube
  walkthrough is the standard workaround for portfolios)
- [ ] Add screenshots and the walkthrough link to `README.md`
