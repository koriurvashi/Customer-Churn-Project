"""Generate the README charts from the cleaned churn dataset.

Usage:
    python scripts/generate_charts.py            # run from the repo root
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "churn_cleaned_data.csv"
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

NAVY, ORANGE, GREY, LIGHT = "#14213D", "#F28C38", "#6A7487", "#E6E3DA"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": GREY,
    "axes.labelcolor": NAVY,
    "xtick.color": NAVY,
    "ytick.color": NAVY,
    "axes.titleweight": "bold",
    "axes.titlesize": 15,
    "axes.titlecolor": NAVY,
})

df = pd.read_csv(DATA, parse_dates=["cancellation_date"])


def rate_chart(column, order, title, filename):
    g = df.groupby(column)["Churn_Flag"].agg(["mean", "sum", "count"]).reindex(order)
    fig, ax = plt.subplots(figsize=(6.4, 4))
    colors = [ORANGE if v == g["mean"].max() else NAVY for v in g["mean"]]
    bars = ax.bar(g.index, g["mean"] * 100, color=colors, width=0.55)
    for bar, (_, row) in zip(bars, g.iterrows()):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5,
                f"{row['mean'] * 100:.0f}%\n({int(row['sum'])} of {int(row['count'])})",
                ha="center", va="bottom", fontsize=11, color=NAVY)
    ax.set_ylim(0, 105)
    ax.set_ylabel("Churn rate (%)")
    ax.set_title(title, loc="left")
    fig.tight_layout()
    fig.savefig(OUT / filename, dpi=160)
    plt.close(fig)


rate_chart("plan_type", ["Basic", "Standard", "Premium"],
           "Churn rate by plan", "01_churn_by_plan.png")
rate_chart("contract_type", ["Monthly", "Annual"],
           "Churn rate by contract type", "02_churn_by_contract.png")

# Monthly churn trend
trend = (df.dropna(subset=["cancellation_date"])
           .groupby(df["cancellation_date"].dt.to_period("M")).size())
fig, ax = plt.subplots(figsize=(6.4, 4))
ax.plot(trend.index.astype(str), trend.values, color=NAVY, marker="o", linewidth=2.5, markersize=9)
ax.fill_between(range(len(trend)), trend.values, color=ORANGE, alpha=0.18)
ax.set_yticks(range(0, int(trend.max()) + 2))
ax.set_ylim(0, trend.max() + 1)
ax.set_ylabel("Customers who cancelled")
ax.set_title("Cancellations by month", loc="left")
plt.setp(ax.get_xticklabels(), rotation=0, fontsize=9)
fig.tight_layout()
fig.savefig(OUT / "03_monthly_churn_trend.png", dpi=160)
plt.close(fig)

# Cancellation reasons
reasons = df["cancellation_reason"].value_counts().sort_values()
fig, ax = plt.subplots(figsize=(6.4, 4))
ax.barh(reasons.index, reasons.values, color=NAVY, height=0.55)
for y, v in enumerate(reasons.values):
    ax.text(v + 0.04, y, str(v), va="center", color=NAVY, fontsize=11)
ax.set_xlim(0, reasons.max() + 0.6)
ax.set_xticks(range(0, int(reasons.max()) + 1))
ax.set_xlabel("Customers")
ax.set_title("Why customers cancelled", loc="left")
fig.tight_layout()
fig.savefig(OUT / "04_cancellation_reasons.png", dpi=160)
plt.close(fig)

print("Charts saved to", OUT)
