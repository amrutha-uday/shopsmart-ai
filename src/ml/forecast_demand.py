from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
from statsmodels.tsa.holtwinters import ExponentialSmoothing

from src.ml.forecast_data import split_orders

CHART_DIR = Path(__file__).resolve().parent.parent.parent / "docs" / "forecast"
CHART_DIR.mkdir(parents=True, exist_ok=True)

TEST_DAYS = 14

train, test = split_orders(test_days=TEST_DAYS)

print(f"Training: {train.index[0].date()} to {train.index[-1].date()} ({len(train)} days)")
print(f"Test:     {test.index[0].date()} to {test.index[-1].date()} ({len(test)} days)")
print()


def errors(actual, forecast):
    """Return MAE and RMSE."""
    mae = mean_absolute_error(actual, forecast)
    rmse = mean_squared_error(actual, forecast) ** 0.5
    return mae, rmse


# Forecast 1: Same day last week
last_week = train.iloc[-7:].to_numpy()
baseline = pd.Series(np.tile(last_week, 2)[:TEST_DAYS], index=test.index)

# Forecast 2: Holt-Winters without weekly seasonality
no_season = ExponentialSmoothing(
    train, trend="add", seasonal=None
).fit()

no_season_forecast = no_season.forecast(TEST_DAYS)

# Forecast 3: Holt-Winters with weekly seasonality
model = ExponentialSmoothing(
    train,
    trend="add",
    seasonal="add",
    seasonal_periods=7
).fit()

forecast = model.forecast(TEST_DAYS)

# Compare all three forecasts
results = pd.DataFrame(
    {
        "Baseline (same day last week)": errors(test, baseline),
        "Holt-Winters without weekly pattern": errors(test, no_season_forecast),
        "Holt-Winters with weekly pattern": errors(test, forecast),
    },
    index=["MAE", "RMSE"],
).T.round(2)

print("Forecast comparison:")
print(results)
print()

print(
    f"The Holt-Winters forecast is off by about "
    f"{results.loc['Holt-Winters with weekly pattern', 'MAE']:.1f} "
    "orders a day on average."
)

# Day-by-day comparison
print()
print("Day-by-day forecast:")
table = pd.DataFrame({
    "actual": test,
    "forecast": forecast.round(1)
})
table["error"] = (table["actual"] - table["forecast"]).round(1)
print(table.to_string())

# Plot forecast against actual orders
plt.figure(figsize=(10, 4))

history = train.iloc[-42:]

plt.plot(history.index, history, label="Training data")
plt.plot(test.index, test, label="Actual orders", marker="o")
plt.plot(test.index, forecast, label="Holt-Winters forecast", linestyle="--", marker="o")
plt.plot(test.index, baseline, label="Baseline", linestyle=":")

plt.title("Forecasting the Next 14 Days of Orders")
plt.xlabel("Date")
plt.ylabel("Orders")
plt.legend()
plt.tight_layout()

plt.savefig(CHART_DIR / "2_forecast_vs_actual.png")
plt.close()

print()
print(f"Saved chart to {CHART_DIR}")