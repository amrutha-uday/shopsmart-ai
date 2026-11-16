# Lab 6 Notes

## 1. Why is it better to wrap a model in a function with clear inputs and outputs than to leave it in a script?

Wrapping a model in a function makes it easier to reuse, test and maintain. Other programs can call the function without running the entire script. It also makes the model easier to integrate into applications and AI tools.

## 2. What does validation protect against? Give one example from your own code.

Validation protects the program from incorrect or incomplete inputs. For example, in the churn prediction function, an unsupported contract type such as "Weekly" raises a ValueError instead of allowing an invalid prediction.

## 3. Explain each of these in the reorder logic, in plain words.

- Expected demand: The estimated number of product units customers will buy.
- Safety stock: Extra stock kept as a buffer in case the forecast is inaccurate.
- Target stock: Expected demand plus safety stock.
- Reorder quantity: The additional units that should be ordered after considering current stock.

## 4. Which product needs the biggest reorder, and which will run out before delivery? Explain why, using numbers from your demo output.

Dish soap needs the biggest reorder, approximately 144 units, because its current stock is only 90 units while expected demand is around 230 units.

Body lotion is expected to run out before delivery. It has only 45 units in stock and a lead time of 5 days. Its expected demand before delivery is greater than the available stock.

## 5. What does a test give you that running the demo script does not? Describe what happened when you broke the code on purpose.

A demo script shows whether the program works with selected examples. Automated tests check different conditions and help identify errors.

When I intentionally removed the protection against negative reorder quantities, two tests failed and fourteen passed. After restoring the original code, all sixteen tests passed again. This showed that automated tests can detect bugs.