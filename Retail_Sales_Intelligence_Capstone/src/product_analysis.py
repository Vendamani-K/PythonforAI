
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from data_loader import load_dataset


def analyze_products():

    # Load cleaned dataset
    df = load_dataset()

    # Category analysis
    category_data = (
        df.groupby("Category")
        .agg({
            "Sales": "sum",
            "Profit": "sum",
            "Quantity": "sum"
        })
        .reset_index()
    )

    print("\n========== PRODUCT CATEGORY ANALYSIS ==========")

    print(category_data.to_string(index=False))

    # Sub-category analysis
    subcategory_data = (
        df.groupby("Sub-Category")
        .agg({
            "Sales": "sum",
            "Profit": "sum",
            "Quantity": "sum"
        })
        .reset_index()
    )

    # Top 5 profitable sub-categories
    top_products = subcategory_data.sort_values(
        by="Profit",
        ascending=False
    ).head(5)

    print("\n========== TOP 5 PROFITABLE SUB-CATEGORIES ==========")

    print(top_products.to_string(index=False))

    # Bottom 5 sub-categories
    bottom_products = subcategory_data.sort_values(
        by="Profit",
        ascending=True
    ).head(5)

    print("\n========== LOWEST 5 SUB-CATEGORIES BY PROFIT ==========")

    print(bottom_products.to_string(index=False))

    # Identify loss-making sub-categories
    loss_products = subcategory_data[
        subcategory_data["Profit"] < 0
    ]

    print("\n========== LOSS-MAKING SUB-CATEGORIES ==========")

    print(loss_products.to_string(index=False))

    # Visualization
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(10, 6))

    sns.barplot(
        data=category_data,
        x="Category",
        y="Sales"
    )

    plt.title("Sales by Product Category")
    plt.xlabel("Category")
    plt.ylabel("Total Sales")

    plt.tight_layout()
    plt.savefig("product_category_sales.png")
    plt.show()

    # Profit by sub-category
    subcategory_sorted = subcategory_data.sort_values(
        by="Profit",
        ascending=False
    )

    plt.figure(figsize=(12, 8))

    sns.barplot(
        data=subcategory_sorted,
        x="Profit",
        y="Sub-Category"
    )

    plt.title("Profit by Product Sub-Category")
    plt.xlabel("Total Profit")
    plt.ylabel("Sub-Category")

    plt.tight_layout()
    plt.savefig("product_subcategory_profit.png")
    plt.show()

    print("\nProduct analysis completed successfully!")


if __name__ == "__main__":
    analyze_products()
