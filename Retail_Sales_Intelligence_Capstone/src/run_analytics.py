
# src/run_analytics.py

from data_loader import load_dataset

from analytics import (
    calculate_total_sales,
    calculate_total_profit,
    calculate_total_quantity,
    calculate_profit_margin,
    sales_by_category,
    profit_by_region,
    profit_by_subcategory
)


# Load cleaned dataset
df = load_dataset()


print("\n========== BUSINESS KPIs ==========")

print("Total Sales:", round(calculate_total_sales(df), 2))

print("Total Profit:", round(calculate_total_profit(df), 2))

print("Total Quantity:", calculate_total_quantity(df))

print(
    "Profit Margin:",
    round(calculate_profit_margin(df), 2),
    "%"
)


print("\n========== SALES BY CATEGORY ==========")

print(sales_by_category(df))


print("\n========== PROFIT BY REGION ==========")

print(profit_by_region(df))


print("\n========== PROFIT BY SUB-CATEGORY ==========")

print(profit_by_subcategory(df))
