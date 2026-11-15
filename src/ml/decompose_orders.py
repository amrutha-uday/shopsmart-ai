from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

from src.ml.forecast_data import load_orders

CHART_DIR = Path(__file__).resolve().parent.parent.parent / "docs" / "forecast"
CHART_DIR.mkdir(parents=True, exist_ok=True)

orders = load_orders()

# Separate orders into trend, weekly pattern and noise
parts = seasonal_decompose(orders, model="additive", period=7)

figure = parts.plot()
figure.set_size_inches(9, 7)
plt.tight_layout()
plt.savefig(CHART_DIR / "1_decomposition.png")
plt.close()

trend = parts.trend.dropna()

print(f"Days in the data: {len(orders)}")
print(f"Trend near the start: {trend.iloc[0]:.1f} orders a day")
print(f"Trend near the end:   {trend.iloc[-1]:.1f} orders a day")
print()

print("Weekly pattern:")
weekly = parts.seasonal.iloc[:7]

for date, effect in weekly.items():
    print(f" {date.day_name():<9} {effect:+.1f}")

print()
print(f"Typical size of the leftover noise: about {parts.resid.dropna().std():.1f} orders")
print(f"Saved chart to {CHART_DIR}")