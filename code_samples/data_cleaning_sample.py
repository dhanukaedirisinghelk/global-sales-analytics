"""Excerpt: core cleaning rules. Needs pandas."""
import numpy as np
import pandas as pd

def clean(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.drop_duplicates().copy()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    for col in ("sales", "profit", "quantity", "discount"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["order_id", "order_date", "sales", "profit", "quantity"])
    df = df.fillna({"discount": 0})
    # zero sales gives a blank margin instead of a divide error
    df["profit_margin"] = df["profit"] / df["sales"].replace(0, np.nan)
    df["order_year"] = df["order_date"].dt.year
    return df
