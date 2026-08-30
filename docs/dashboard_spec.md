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
Fast, exec-level glance — answers "how are we doing right now."
- Card visuals: Total Revenue, Fulfillment Rate %, Avg Order-to-Ship Days,
  Partial Fulfillment Rate %
- Line chart: Fulfillment Rate % Trend (by month)
- Bar chart: Fulfillment Rate % by Warehouse (sorted lowest first —
  surfaces the problem warehouse immediately)
- Bar chart: Partial Fulfillment Rate % by Product Line
- Slicers: Year, Warehouse Name, Country, Region

## Page 2: Deep-Dive & Operations
Click-in detail — answers "why, and where's the specific problem." Merges
the product-level and warehouse-level detail views into one working page,
the kind a client would actually use in a weekly review.
- Matrix visual: Product Line × Subcategory, showing Total Revenue and
  Gross Contribution
- Scatter chart: Avg Order-to-Ship Days vs. Total Fulfillment Cost, one dot
  per SKU, sized by revenue — flags products that are both slow and
  expensive to fulfill
- Table: Warehouse, Region, Fulfillment Rate %, Avg Order-to-Ship Days,
  Order Count — sortable, with conditional-formatted background color on
  Fulfillment Rate %
- Map visual: warehouses plotted by latitude/longitude, bubble-sized by
  Fulfillment Rate %. Built on Power BI's classic Map visual due to the
  free-tier license limit on the newer Azure Maps visual — functionally
  complete, though Microsoft has flagged this visual type for future
  retirement.
- Slicers: Year, Warehouse Name, Country

## Interactivity
- Cross-filtering enabled between all visuals on a page
- Slicers scoped per page rather than synced globally (Page 2 intentionally
  drops the Region slicer, since Warehouse Name + Country already cover
  location filtering without redundancy)

## What this project is meant to demonstrate
- Real star-schema modeling, not a flat-file report
- DAX beyond SUM/AVERAGE — time intelligence, RANKX, conditional measures
- An operations-focused use case (fulfillment), complementing the
  sales-focused Tableau project — together they cover both sides of a
  typical BI Assessment engagement
- Practical judgment under real constraints (e.g. building a functional
  map visual within a free-tier licensing limit rather than skipping it)

## Publishing checklist
- [x] Import all 5 CSVs into Power BI Desktop
- [x] Build relationships per `docs/star_schema.md`
- [x] Mark dim_date as a date table
- [x] Build measures per `docs/dax_measures.md`
- [x] Build the 2 pages per the spec above
- [ ] Export a PDF or take screenshots (Power BI doesn't have a free public
      hosting option like Tableau Public — screenshots + a short Loom/YouTube
      walkthrough is the standard workaround for portfolios)
- [ ] Add screenshots and the walkthrough link to `README.md`
- [ ] Add the .pbix file itself to the repo alongside the data/docs, so
      reviewers can open the real model directly
