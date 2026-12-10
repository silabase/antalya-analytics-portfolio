# Antalya Tourism Demand & Visitor Insights

> Visitor markets, seasonality, spend and campaign efficiency

**Antalya portfolio case study** · Power BI · DAX · Power Query · Python · Interactive Demo

[Open interactive demo](demo.html) · [فارسی](README_FA.md) · [Türkçe](README_TR.md)

## Business goal
Understand source markets and seasonality, compare campaign efficiency and plan destination capacity.

## KPI focus
Visitors, Bookings, Average spend, Campaign ROI, Top market

## Data and privacy
All records are **synthetic demonstration data**. They are not real records and must not be used for operational decisions. No personal or sensitive real data is included.

## Run the demo
Open `demo.html` in a modern browser. No server, login, package installation or internet connection is required. Use month/category filters, switch between English/Persian/Turkish, and explore Overview, Trends and AI & Insights.

## Build in Power BI Desktop
1. Get Data → Text/CSV → `data/sample_data.csv`.
2. Apply the starter transformation in `powerquery/transform.m`.
3. Add measures from `dax/measures.dax`.
4. Build report pages around the KPI focus above.
5. Validate KPI definitions with a domain owner before using real data.

## Analytics layer
The Python script calculates a transparent 3-month moving-average baseline. It is not a validated production machine-learning model.

## Live presentation (3 minutes)
1. Explain the business problem in one sentence.
2. Change month filter and explain KPI movement.
3. Select a category and compare.
4. Open Trends and describe seasonality.
5. Open AI & Insights and explain baseline limitations.

## Roadmap
1. Confirm business definitions and KPI owners.
2. Replace synthetic data with approved, privacy-safe extracts.
3. Validate data quality and semantic model.
4. Build and test Power BI report.
5. Evaluate forecast against a holdout period.
6. Publish through an approved Power BI tenant.

## Important limitation
The browser demo is an interactive portfolio prototype, not a hosted Power BI report. A `.pbix` file and Power BI Service publication require Power BI Desktop and an authorized tenant.
