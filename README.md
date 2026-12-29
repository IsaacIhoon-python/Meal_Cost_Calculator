# Meal Cost Calculator

A Python CLI calculator that computes a complete meal bill including children's/adult meals, drinks, appetizers, sales tax, tip percentage, and payment change in Nigerian Naira (`₦`).

## Run Locally

```bash
python3 meal_cost_calculator.py
```

## Fixes Made

- Renamed `Meal_Price_Calculator` to `meal_cost_calculator.py`.
- Fixed the tip percentage prompt (`₦0` → `e.g., 10 for 10%, 0 if none`).
- Added validation for non-negative prices, quantities, and rates.
- Handled insufficient payment cleanly and formatted currency with thousands separators.

## License

MIT — see [LICENSE](LICENSE).
