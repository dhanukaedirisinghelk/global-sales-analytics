"""Excerpt: margin by sub-category. Needs pandas and plotly."""
import plotly.express as px

def margin_chart(df):
    g = df.groupby("sub_category", as_index=False)[["sales", "profit"]].sum()
    g["margin"] = g["profit"] / g["sales"]
    g = g.sort_values("margin")
    g["status"] = ["Loss" if m < 0 else "Thin" if m < 0.08 else "Healthy" for m in g["margin"]]
    fig = px.bar(g, x="margin", y="sub_category", orientation="h", color="status",
                 color_discrete_map={"Loss": "#d9604c", "Thin": "#f2b544", "Healthy": "#2f6f9f"})
    fig.update_yaxes(categoryorder="array", categoryarray=g["sub_category"])
    fig.update_xaxes(tickformat=".0%")
    return fig
