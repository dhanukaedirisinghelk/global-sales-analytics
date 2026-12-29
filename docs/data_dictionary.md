# Data dictionary
Grain: one row per order line. An order can have several rows.

| Field | Type | Description |
|---|---|---|
| row_id | integer | Source row number |
| order_id | text | Order identifier |
| order_date, ship_date | date | When ordered and shipped |
| ship_mode | text | Shipping service |
| order_priority | text | Critical, High, Medium or Low |
| customer_id, customer_name | text | Customer |
| segment | text | Consumer, Corporate or Home Office |
| country, region, market | text | Geography. Markets: APAC, EU, US, LATAM, EMEA, Africa, Canada |
| product_id, product_name | text | Product |
| category, sub_category | text | Technology, Furniture or Office Supplies, and its sub-group |
| sales | decimal | Line sales value |
| quantity | integer | Units |
| discount | decimal | Fraction from 0 to 1 |
| profit | decimal | Line profit; negative means a loss |
| shipping_cost | decimal | Line shipping cost |

## Derived fields
| Field | Definition |
|---|---|
| profit_margin | profit / sales; blank if sales is zero |
| order_year | Year of order_date |
| order_month | Month of order_date (1 to 12) |

## Cleaning rules
Exact duplicate rows are removed. Rows without order_id, order_date, sales, profit or quantity are dropped. Blank discount and shipping_cost become 0.
