# Lab 5 – Demand Forecasting Notes

## 1. Why can't we split time-series data randomly? What did we do instead?

We cannot split time-series data randomly because it may mix past and future information, which can make the model's evaluation unfair. Instead, we used the first 351 days for training and the last 14 days for testing. This helps us test how well the model predicts future orders using past data.

## 2. Describe the trend, weekly pattern and noise in ShopSmart orders, using numbers from Step 3.

ShopSmart's order trend increases from 99.0 orders per day at the beginning to 135.6 orders per day near the end, showing steady business growth.

The weekly pattern shows that Friday is the busiest day, with about 14.7 orders above the trend. Thursday is also busy (+12.3). Monday is the quietest day, with 14.9 orders below the trend. Tuesday and Sunday are also below the trend.

The typical leftover noise is about 4.4 orders, which means daily orders can vary slightly even after considering the trend and weekly pattern.

## 3. Compare the MAE of three forecasts in Step 4. What does the comparison tell you about the weekly pattern and baseline?

The baseline forecast has an MAE of 6.64, while Holt-Winters without a weekly pattern has an MAE of 8.92. Holt-Winters with a weekly pattern performs best, with the lowest MAE of 3.13.

This shows that including the weekly pattern improves forecast accuracy. It also performs better than the simple baseline, meaning the model learns useful patterns from the order data.

## 4. Explain in plain words what MAE of about 3 orders/day means. If advising the operations team, how many extra orders' worth of riders or stock would you suggest as a buffer, and why?

An MAE of about 3.1 orders per day means that the forecast is usually wrong by approximately 3 orders per day compared to the actual number of orders.

I would recommend keeping an extra capacity of around 5 orders per day as a buffer for riders and stock. This provides some flexibility to handle unexpected increases in demand and helps avoid shortages or delivery delays.

## 5. Why is it important to compare a forecast with a simple baseline before trusting it?

Comparing a forecast with a simple baseline helps us understand whether a more advanced model is actually performing better. If the advanced model cannot beat a simple method, it may not be useful. In our project, Holt-Winters with a weekly pattern achieved an MAE of 3.13, compared to the baseline MAE of 6.64. This shows that our advanced model provides a more accurate forecast.

