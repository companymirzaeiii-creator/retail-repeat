import pandas as pd
from dataset import dataset

with dataset() as archive:
    rows = pd.read_csv(archive.open("Online_Retail.csv"), encoding="latin1")
print("Raw lines", len(rows))
sales = rows.loc[rows.CustomerID.notna() & (rows.Quantity > 0) &
                 (rows.UnitPrice > 0) & ~rows.InvoiceNo.str.startswith("C")].copy()
sales["day"] = pd.to_datetime(sales.InvoiceDate, format="%m/%d/%y %H:%M").dt.normalize()
print("Eligible lines", len(sales), sales.day.min(), sales.day.max())
cutoff = pd.Timestamp("2011-09-01")
history = sales[sales.day < cutoff]
future = sales[(sales.day >= cutoff) & (sales.day < cutoff + pd.Timedelta(days=90))]
assert history.day.max() < future.day.min() and sales.day.max() >= cutoff + pd.Timedelta(days=90)
customers = history.groupby("CustomerID").day.agg(["max", "nunique"])
customers["recency"] = pd.cut((cutoff - customers["max"]).dt.days, [0, 30, 90, 365],
                             labels=["1–30 days", "31–90 days", "91+ days"])
customers["frequency"] = pd.cut(customers["nunique"],
                               [0, 1, 3, float("inf")], labels=["1", "2–3", "4+"])
customers["returned"] = customers.index.isin(future.CustomerID)
groups = customers.groupby(["recency", "frequency"], observed=True).returned
summary = groups.agg(customers="size", repeat_buyers="sum", rate="mean")
assert summary.customers.sum() == len(customers)
print(len(customers), customers.returned.mean(), summary)
summary.to_csv("results.csv")
chart = summary.rate.unstack().mul(100).plot.bar(
    color=["#92b9d1", "#24678a", "#e38144"], rot=0, figsize=(9, 5))
chart.set(title="Who bought again within 90 days?", ylabel="Repeat buyers (%)",
          xlabel="Time since last purchase", ylim=(0, 105))
chart.legend(title="Prior purchase days")
chart.figure.savefig("results.png", dpi=150, bbox_inches="tight")
