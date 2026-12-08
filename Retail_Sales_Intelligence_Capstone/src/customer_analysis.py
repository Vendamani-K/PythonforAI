
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from data_loader import load_dataset


def analyze_customer_segments():

    # Load cleaned dataset
    df = load_dataset()

    # Group data by customer segment
    segment_data = (
        df.groupby("Segment")
        .agg({
            "Sales": "sum",
            "Profit": "sum",
            "Quantity": "sum"
        })
        .reset_index()
    )

    # Rename columns
    segment_data.rename(
        columns={
            "Sales": "Total Sales",
            "Profit": "Total Profit",
            "Quantity": "Total Quantity"
        },
        inplace=True
    )

    print("\n========== CUSTOMER SEGMENT ANALYSIS ==========")

    print(segment_data.to_string(index=False))

    # Find highest sales segment
    highest_sales = segment_data.loc[
        segment_data["Total Sales"].idxmax()
    ]

    # Find highest profit segment
    highest_profit = segment_data.loc[
        segment_data["Total Profit"].idxmax()
    ]

    print("\n========== BUSINESS INSIGHTS ==========")

    print("Highest Sales Segment:", highest_sales["Segment"])
    print("Total Sales:", round(highest_sales["Total Sales"], 2))

    print("Highest Profit Segment:", highest_profit["Segment"])
    print("Total Profit:", round(highest_profit["Total Profit"], 2))

    # Create sales visualization
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(10, 6))

    sns.barplot(
        data=segment_data,
        x="Segment",
        y="Total Sales"
    )

    plt.title("Sales by Customer Segment")
    plt.xlabel("Customer Segment")
    plt.ylabel("Total Sales")

    plt.tight_layout()
    plt.savefig("sales_by_segment.png")
    plt.show()

    # Create profit visualization
    plt.figure(figsize=(10, 6))

    sns.barplot(
        data=segment_data,
        x="Segment",
        y="Total Profit"
    )

    plt.title("Profit by Customer Segment")
    plt.xlabel("Customer Segment")
    plt.ylabel("Total Profit")

    plt.tight_layout()
    plt.savefig("profit_by_segment.png")
    plt.show()

    print("\nCustomer segment analysis completed successfully!")


if __name__ == "__main__":
    analyze_customer_segments()
