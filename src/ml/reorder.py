import math
from functools import lru_cache
from pathlib import Path

import pandas as pd

from src.ml.forecast import forecast_demand, forecast_error

INVENTORY_PATH = (
    Path(__file__).resolve().parent.parent.parent
    / "data"
    / "inventory.csv"
)

SAFETY_FACTOR = 2.0


@lru_cache(maxsize=1)
def _load_inventory():
    return pd.read_csv(INVENTORY_PATH).set_index("sku")


def recommend_reorder(sku, days):
    """Recommend how many units of a product to order."""
    inventory = _load_inventory()

    if sku not in inventory.index:
        raise ValueError(
            f"Unknown SKU {sku!r}. Known SKUs: {list(inventory.index)}"
        )

    if isinstance(days, bool) or not isinstance(days, int) or days < 1:
        raise ValueError(
            f"days must be a whole number of 1 or more, got {days!r}"
        )

    item = inventory.loc[sku]
    current_stock = int(item["current_stock"])
    lead_time = int(item["lead_time_days"])
    planning_days = lead_time + days

    # 1. Estimate customer demand
    orders_per_day = [
        day["forecast_orders"]
        for day in forecast_demand(planning_days)
    ]

    units_per_order = (
        float(item["share_of_orders"]) * float(item["units_per_order"])
    )

    expected_demand = sum(orders_per_day) * units_per_order
    demand_before_delivery = (
        sum(orders_per_day[:lead_time]) * units_per_order
    )

    # 2. Calculate safety stock
    safety_orders = (
        SAFETY_FACTOR * forecast_error() * math.sqrt(planning_days)
    )
    safety_stock = safety_orders * units_per_order

    # 3. Calculate reorder quantity
    target_stock = expected_demand + safety_stock
    reorder_quantity = max(
    0, math.ceil(target_stock - current_stock)
)

    runs_out_first = current_stock < demand_before_delivery

    if reorder_quantity == 0:
        summary = (
            f"No reorder needed. The {current_stock} units in stock cover "
            f"the expected demand of about {round(expected_demand)} units "
            f"over the next {planning_days} days."
        )
    else:
        summary = (
            f"Order {reorder_quantity} units of {item['name']}. "
            f"Stock is {current_stock}; about {round(expected_demand)} "
            f"units are expected to sell over the next {planning_days} "
            f"days ({lead_time} until delivery plus {days} of cover), "
            f"plus a cushion of {round(safety_stock)}."
        )

    if runs_out_first:
        summary += (
            " Warning: stock is expected to run out before a new order can arrive."
        )

    return {
        "sku": str(sku),
        "name": str(item["name"]),
        "current_stock": current_stock,
        "lead_time_days": lead_time,
        "cover_days": days,
        "expected_demand_units": round(expected_demand),
        "safety_stock_units": round(safety_stock),
        "reorder_quantity": int(reorder_quantity),
        "runs_out_before_delivery": bool(runs_out_first),
        "summary": summary,
    }