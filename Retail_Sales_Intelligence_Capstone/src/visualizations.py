
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from data_loader import load_dataset


def create_visualizations():

    # Load cleaned dataset
    df = load_dataset()

    # Set chart style
    sns.set_theme(style="whitegrid")

    # 1. Sales by Category
    plt.figure(figsize=(8, 5))

    category_sales = df.groupby("Category")["Sales"].sum().reset_index()

    sns.barplot(
        data=category_sales,
        x="Category",
        y="Sales"
    )

    plt.title("Sales by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig("sales_by_category.png")
    plt.show()

    # 2. Profit by Region
    plt.figure(figsize=(8, 5))

    region_profit = df.groupby("Region")["Profit"].sum().reset_index()

    sns.barplot(
        data=region_profit,
        x="Region",
        y="Profit"
    )

    plt.title("Profit by Region")
    plt.xlabel("Region")
    plt.ylabel("Total Profit")
    plt.tight_layout()
    plt.savefig("profit_by_region.png")
    plt.show()

    # 3. Profit by Sub-Category
    plt.figure(figsize=(10, 7))

    subcategory_profit = (
        df.groupby("Sub-Category")["Profit"]
        .sum()
        .reset_index()
        .sort_values(by="Profit", ascending=False)
    )

    sns.barplot(
        data=subcategory_profit,
        x="Profit",
        y="Sub-Category"
    )

    plt.title("Profit by Sub-Category")
    plt.xlabel("Total Profit")
    plt.ylabel("Sub-Category")
    plt.tight_layout()
    plt.savefig("profit_by_subcategory.png")
    plt.show()

    print("All visualizations created successfully!")


if __name__ == "__main__":
    create_visualizations()
