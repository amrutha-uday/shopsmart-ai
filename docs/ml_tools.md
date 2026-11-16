# ML Tools Sheet

## 1. predict_churn(customer)

**What it does:** Predicts how likely a customer is to leave.

**Input:** A customer dictionary containing tenure, monthly charges, support tickets, late payments, app engagement and contract type.

**Output:** Churn probability, at-risk status, threshold and model name.

**Example call:**
```python
predict_churn(steady_customer)
```

**Errors it raises:** Raises ValueError if required fields are missing, values are invalid, or the contract type is unsupported.

## 2. forecast_demand(days)

**What it does:** Predicts the number of customer orders for upcoming days.

**Input:** A whole number between 1 and 60.

**Output:** A list containing forecast dates and predicted order counts.

**Example call:**
```python
forecast_demand(7)
```

**Errors it raises:** Raises ValueError if days is not a whole number between 1 and 60.

## 3. recommend_reorder(sku, days)

**What it does:** Calculates how many units of a product should be reordered.

**Input:** Product SKU and number of days of stock coverage required after delivery.

**Output:** Product details, current stock, expected demand, safety stock, reorder quantity and stock-out warning.

**Example call:**
```python
recommend_reorder("LOTION-400", 7)
```

**Errors it raises:** Raises ValueError if the SKU is unknown or days is not a whole number of at least 1.