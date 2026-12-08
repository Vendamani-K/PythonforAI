
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from data_loader import load_dataset


def analyze_sales_trends():

    # Load cleaned dataset
    df = load_dataset()

    # Convert Order Date into datetime format
    df["Order Date"] = pd.to_datetime(df["Order Date"])

    # Extract year and month
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.month

    # Calculate monthly sales and profit
    monthly_data = (
        df.groupby(["Year", "Month"])
        .agg({
            "Sales": "sum",
            "Profit": "sum"
        })
        .reset_index()
    )

    # Create monthly date column
    monthly_data["Date"] = pd.to_datetime(
        monthly_data[["Year", "Month"]].assign(DAY=1)
    )

    print("\n========== MONTHLY SALES AND PROFIT ==========")
    print(monthly_data.head(12))

    # Find highest and lowest profit months
    highest_profit = monthly_data.loc[
        monthly_data["Profit"].idxmax()
    ]

    lowest_profit = monthly_data.loc[
        monthly_data["Profit"].idxmin()
    ]

    print("\n========== PROFIT INSIGHTS ==========")

    print(
        "Highest Profit Month:",
        highest_profit["Date"].strftime("%B %Y")
    )

    print(
        "Highest Profit:",
        round(highest_profit["Profit"], 2)
    )

    print(
        "Lowest Profit Month:",
        lowest_profit["Date"].strftime("%B %Y")
    )

    print(
        "Lowest Profit:",
        round(lowest_profit["Profit"], 2)
    )

    # Set chart style
    sns.set_theme(style="whitegrid")

    # Monthly Sales Chart
    plt.figure(figsize=(12, 6))

    sns.lineplot(
        data=monthly_data,
        x="Date",
        y="Sales",
        marker="o"
    )

    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("monthly_sales_trend.png")
    plt.show()

    # Monthly Profit Chart
    plt.figure(figsize=(12, 6))

    sns.lineplot(
        data=monthly_data,
        x="Date",
        y="Profit",
        marker="o"
    )

    plt.title("Monthly Profit Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Profit")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("monthly_profit_trend.png")
    plt.show()

    print("\nSales and profit trend analysis completed!")


if __name__ == "__main__":
    analyze_sales_trends()
