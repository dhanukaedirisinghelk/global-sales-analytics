# KPI dictionary
All KPIs respect the dashboard filters.

| KPI | Formula | Grain | Caveats |
|---|---|---|---|
| Sales | sum(sales) | Any grouping | Currency shown as dollars |
| Profit | sum(profit) | Any grouping | Includes loss-making lines |
| Margin % | sum(profit) / sum(sales) | Any grouping | Not the average of line margins |
| Orders | distinct count of order_id | Order | Not the row count; group totals may not add up |
| Avg. shipping cost | mean(shipping_cost) | Order line | Per line, not per order |
| YoY delta | (latest - previous) / abs(previous) | Calendar year | Compares the last two years in the filtered data; a part year distorts it |
| Cohort retention | customers ordering n months after first order / cohort size | First-order month | First order is the first within the filtered data |
| Repeat rate | customers with more than one order / all customers | Customer | Depends on the date range |
| Pareto share | smallest share of customers, ranked by sales, reaching 80% of sales | customer_id | One person with several IDs counts more than once |
