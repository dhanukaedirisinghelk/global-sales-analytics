# Architecture

```mermaid
flowchart LR
  A[Excel / CSV] --> B[data_import] --> C[data_cleaning] --> D[data_validation] --> E[(Parquet + CSV)]
  E --> F[Streamlit dashboard]
  F --> G[analysis: pandas]
  F --> H[(temporary SQLite)]
  G --> I[visualization: Plotly]
  F --> J[report: PDF]
```

| Component | Responsibility |
|---|---|
| data_import | Loads the file and converts column names to snake_case |
| data_cleaning | Types, duplicates, missing values, derived fields, saving |
| data_validation | Required columns, null limits and impossible values |
| analysis | Rollups, yearly figures, cohorts, Pareto, RFM, read-only SQL |
| visualization | Shared Plotly chart builders |
| report | Builds the filtered summary and exports it to PDF |
| dashboard | Sidebar filters, six pages, caching |

Notes:
- There is no database server. Parquet is the stored dataset; SQLite exists only in memory for queries.
- The SQL explorer runs on the currently filtered rows.
- Dashboard charts are calculated with pandas. The SQL files document analysis queries; the schema file also builds the explorer's table.
- Notebooks are used for exploration and explanation and import the shared modules.
