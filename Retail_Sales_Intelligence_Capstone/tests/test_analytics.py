
import pandas as pd


def test_total_sales_calculation():

    df = pd.DataFrame({
        "Sales": [100, 200, 300],
        "Profit": [20, 40, 60],
        "Quantity": [1, 2, 3]
    })

    total_sales = df["Sales"].sum()

    assert total_sales == 600


def test_total_profit_calculation():

    df = pd.DataFrame({
        "Sales": [100, 200, 300],
        "Profit": [20, 40, 60],
        "Quantity": [1, 2, 3]
    })

    total_profit = df["Profit"].sum()

    assert total_profit == 120


def test_profit_margin_calculation():

    total_sales = 1000
    total_profit = 200

    profit_margin = (total_profit / total_sales) * 100

    assert profit_margin == 20.0


def test_category_sales_analysis():

    df = pd.DataFrame({
        "Category": ["Technology", "Furniture", "Technology"],
        "Sales": [500, 300, 200]
    })

    category_sales = df.groupby("Category")["Sales"].sum()

    assert category_sales["Technology"] == 700
    assert category_sales["Furniture"] == 300
