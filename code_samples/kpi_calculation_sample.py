"""Excerpt: headline KPIs. Expects a cleaned pandas DataFrame."""

def headline_kpis(df):
    sales, profit = df["sales"].sum(), df["profit"].sum()
    return {"sales": sales, "profit": profit,
            "margin": profit / sales if sales else 0,
            "orders": df["order_id"].nunique(),  # distinct orders, not rows
            "avg_shipping_cost": df["shipping_cost"].mean()}

def yoy_sales(df):
    """Latest year vs the previous one, or None if not comparable."""
    y = df.groupby("order_year")["sales"].sum()
    if len(y) < 2 or y.index[-1] - y.index[-2] != 1 or y.iloc[-2] == 0:
        return None
    return (y.iloc[-1] - y.iloc[-2]) / abs(y.iloc[-2])
