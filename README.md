# 🌍 Global Sales Analytics

**Project 01 / 100 — Data Science & AI Engineering Portfolio**  
Phase 1 — Data Science and Analytics | Developed by **Dhanuka Edirisinghe**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 📌 Project overview

An end-to-end descriptive and diagnostic analytics solution that turns historical global retail order-line data into interactive business intelligence. The application combines data preparation, exploratory analysis, reusable Python modules, SQL exploration and filter-aware reporting in a six-page Streamlit dashboard.

**Primary deliverable:** Sales Analysis Dashboard.  
**Core technologies:** Python, Pandas and SQL.

## 🎯 Business objectives

- Monitor sales, profit, order volume and shipping costs over time.
- Compare market, regional and product performance.
- Identify loss-making subcategories and discount bands.
- Understand repeat purchasing, customer concentration and cohort retention.
- Enable self-service SQL exploration and downloadable executive reports.

## 📊 Executive KPI summary

| Metric | Result | Latest year vs prior |
|---|---:|---:|
| Total sales | $12,642,502 | +26.3% |
| Total profit | $1,467,457 | +23.9% |
| Distinct orders | 25,035 | +26.9% |
| Average shipping cost per order line | $26.38 | −0.6% |
| Profit margin | 11.6% | — |
| Transaction line items | 51,290 | — |
| Repeat customer rate | 99.4% | — |
| Customers driving 80% of sales | 42.6% | — |

**Scope:** 1 January 2011 to 31 December 2014, all seven markets, all three customer segments and all four order priorities, discounts up to 85%. YoY changes compare 2014 with 2013 under this selection. Monetary values use the dashboard's dollar convention; totals and percentages are displayed at their reported precision.

## 🖥️ Dashboard walkthrough

The six pages share date, market/region, customer segment, order priority and discount-threshold filters.

| Page | Capabilities |
|---|---|
| 01 — Sales & Profit Overview | Executive KPI cards, YoY trends, monthly/quarterly/yearly granularity, market ranking, product sunburst, margin vs discount and SQL preview |
| 02 — Regional Analysis | Regional sales ranking and market-region performance table with sales, profit, discount, orders and margin |
| 03 — Product & Categories | Category/subcategory contribution, comparative margin and discount bars, detailed product rollups |
| 04 — Customer Insights | Repeat customer rate, Pareto revenue concentration, monthly cohort retention heatmap and recency-frequency-monetary (RFM) table |
| 05 — Data Explorer (SQL) | Documented read-only SQL exploration against filtered rows, orders/customers/products/locations tables or views, query result CSV download |
| 06 — Reports | Filtered executive summaries, discount risk, findings, recommendations, optional analyst notes, saved Markdown reports and PDF download |

### Dashboard screenshots

The following aggregate-level screenshots demonstrate the implemented application.

<details open>
<summary><b>Sales Profit Overview</b></summary>

![Sales Profit Overview](docs/dashboard_screenshots/01_sales_profit_overview.png)

</details>

<details open>
<summary><b>Regional Analysis</b></summary>

![Regional Analysis](docs/dashboard_screenshots/02_regional_analysis.png)

</details>

<details>
<summary><b>Product & Categories</b></summary>

![Product and Categories](docs/dashboard_screenshots/03_product_categories.png)

</details>

<details>
<summary><b>Customer Insights</b></summary>

![Customer Insights](docs/dashboard_screenshots/04_customer_insights.png)

</details>

<details>
<summary><b>SQL Data Explorer</b></summary>

![Data Explorer](docs/dashboard_screenshots/05_data_explorer.png)

</details>

<details>
<summary><b>Generate Reports</b></summary>

![Reports](docs/dashboard_screenshots/06_reports.png)

</details>

The Sales & Profit Overview and Customer Insights screenshots contain individual order IDs or customer names/IDs. They are omitted here until sanitized copies are available. Their aggregate findings are documented above and in the project summary.

## 💡 Key business insights

### Market and regional performance

| Market | Sales (rounded) |
|---|---:|
| APAC | $3.59M |
| EU | $2.94M |
| US | $2.30M |
| LATAM | $2.16M |
| EMEA | $806K |
| Africa | $784K |
| Canada | $66.9K |

- APAC accounts for **28.4%** of total sales.
- Central is the largest region label by sales ($2.82M); the label can combine multiple markets.
- Southeast Asia has approximately $884K in sales but a 2.02% margin, compared with North Asia's 19.52% margin. Revenue and profitability should be evaluated together.

### Product profitability

- Technology contributes approximately 38% of sales, Furniture 33% and Office Supplies 30%. These are independently rounded chart labels and need not sum to 100%.
- Paper has the highest displayed subcategory margin (24.2%).
- Tables generated approximately $757K sales but a $64K loss, with −8.5% margin and 29.1% average discount.

### Discount risk

| Discount band | Sales | Profit | Margin |
|---|---:|---:|---:|
| 0% | $6,992,411 | $1,770,695 | 25.3% |
| Above 0% to 20% | $3,719,880 | $511,444 | 13.7% |
| Above 20% to 40% | $1,083,898 | −$187,271 | −17.3% |
| Above 40% (up to 85%) | $846,313 | −$627,411 | −74.1% |

The two bands above 20% account for approximately $1.93M in sales and a combined $814,682 loss. The association between discount and profitability does not demonstrate causality.

### Customer behaviour

- 99.4% of customer IDs placed more than one distinct order within the selected period.
- 42.6% of customer IDs, ranked by sales, account for 80% of sales.
- The cohort retention heatmap shows purchasing activity by months since each customer's first order within the filtered data.
- RFM analysis supports identifying valuable customers and potential re-engagement opportunities.

## 📋 Business recommendations

1. Investigate pricing, discounts and shipping costs for Tables; assess product-market combinations before making changes.
2. Review discount approval thresholds above 20%, and test targeted policies while monitoring margin, volume and customer retention.
3. Examine Southeast Asia's product mix and discount levels relative to more profitable regions.
4. Prioritize retention offers for high-value customers who have not ordered recently.
5. Track revenue growth, profit margin and shipping costs together through recurring executive reporting.

These are proposed actions based on historical observations, not implemented interventions or measured outcomes.

## 🛠️ Technology stack

| Technology | Purpose |
|---|---|
| Python | Modular application and data pipeline |
| Pandas | Cleaning, filtering, business aggregations, cohorts and RFM |
| SQL | Analytical queries and interactive exploration |
| SQLite | Temporary in-memory query engine; no database server |
| Parquet / CSV | Stored analysis-ready datasets |
| Streamlit | Six-page dashboard, filters, caching and report interface |
| Plotly | Interactive charts |
| Jupyter Notebook | Exploratory analysis using shared modules |
| Markdown / PDF | Saved business reports and PDF export |

## 🏗️ System architecture

```mermaid
flowchart TD
    A["Excel / CSV source"] --> B["Data import and schema normalization"]
    B --> C["Cleaning and derived fields"]
    C --> D["Data quality validation"]
    D --> E[("Parquet / CSV")]
    E --> F["Streamlit: shared filters and cache"]
    F --> G["Pandas analytics"]
    G --> H["Plotly charts and KPIs"]
    F --> I["Temporary in-memory SQLite"]
    I --> J["SQL results / CSV download"]
    F --> K["Filtered report / Markdown and PDF"]
```

The dashboard computes charts with Pandas. SQLite is created in memory for SQL exploration of the current filtered rows; it is not persistent storage or a database server.

## 📂 Dataset and preparation

- **Dataset:** Global Superstore; [Kaggle dataset reference](https://www.kaggle.com/datasets/shekpaul/global-superstore).
- **Grain:** One order line per row; an order can span multiple lines.
- **Key dimensions:** Date, market, region, country, customer, segment, order priority, product, category, subcategory and shipping mode.
- **Measures:** Sales, profit, quantity, discount and shipping cost.
- **Preparation:** Normalize column names to snake_case, convert data types, remove exact duplicates, drop rows without order ID/date/sales/profit/quantity, fill blank discounts and shipping costs with zero, and derive margin and order year/month.
- **Validation:** Required fields, null limits and impossible values are checked according to the supplied architecture documentation.
- **Storage:** Processed Parquet and CSV; raw and processed datasets are not distributed in this public showcase.

## 📐 KPI methodology

| KPI | Definition |
|---|---|
| Sales / profit | Sum of the corresponding line-level values |
| Profit margin | Total profit ÷ total sales |
| Orders | Distinct order IDs, not line count |
| Average shipping cost | Mean shipping cost per order line |
| YoY change | (Latest − previous) ÷ absolute previous-year value |
| Repeat rate | Customer IDs with more than one order ÷ all customer IDs |
| Pareto share | Smallest share of customer IDs, ranked by sales, reaching 80% of sales |
| Cohort retention | Customers ordering in month n after their first order ÷ original cohort size |

All metrics respect dashboard filters. Distinct counts need not be additive across groups. Cohorts begin at the first observed order within the filtered data, not necessarily a customer's first-ever purchase.

## 📄 Project documentation

- [Project Summary — PDF](reports/global_sales_analytics_summary.pdf)
- [System architecture](docs/architecture.md)
- [Data dictionary](docs/data_dictionary.md)
- [KPI dictionary](docs/kpi_dictionary.md)

- [Sample system-generated sales report (PDF)](reports/sales_report_2026-12-29_214415.pdf) — existing reference; retain this link only if the reviewed PDF is present in the repository.

## 🔒 Source code availability

This public repository is a professional showcase containing selected documentation, dashboard demonstrations and aggregate analytical results. The complete application source code, notebooks, SQL implementation and development assets are maintained separately in a private development environment. Additional technical detail may be provided for professional evaluation upon request.

No live deployment URL is claimed here.

## ⚠️ Limitations

- The data covers 2011–2014 and does not reflect current retail conditions.
- The dollar convention is shown as in the application; currency conversion has not been independently verified.
- Partial-year filters can distort YoY comparisons. Missing discounts and shipping costs treated as zero may introduce bias.
- Customer-level statistics are dependent on customer identifiers and the selected date range.
- Associations are observational, not causal. This portfolio documentation is based on the supplied dashboard and technical documentation; it is not an independent code, security or data audit.

## 👨‍💻 Author

**Dhanuka Edirisinghe**  
Data Science | Business Intelligence | Data Analytics | AI Engineering  
MSc Technology Management | BSc Management Information Systems

Part of the **100 Data Science & AI Projects Portfolio**.

## © Copyright and intellectual property

Copyright © 2026 Dhanuka Edirisinghe. All rights reserved.

This repository is published for professional portfolio, demonstration and evaluation purposes. Except where permitted by applicable law or GitHub's Terms of Service, no permission is granted to reproduce, modify, redistribute, republish or commercially exploit the author's original materials without prior written authorization.

Third-party datasets, libraries, frameworks and other materials remain subject to their respective licenses and ownership rights. For collaboration, professional inquiries or licensing requests, please contact the author.
