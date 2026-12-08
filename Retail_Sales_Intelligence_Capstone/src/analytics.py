
# src/analytics.py

def calculate_total_sales(df):
    """Calculate total sales."""
    return df["Sales"].sum()


def calculate_total_profit(df):
    """Calculate total profit."""
    return df["Profit"].sum()


def calculate_total_quantity(df):
    """Calculate total quantity sold."""
    return df["Quantity"].sum()


def calculate_profit_margin(df):
    """Calculate overall profit margin."""

    total_sales = calculate_total_sales(df)
    total_profit = calculate_total_profit(df)

    if total_sales == 0:
        return 0

    return (total_profit / total_sales) * 100


def sales_by_category(df):
    """Calculate sales for each category."""

    return (
        df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )


def profit_by_region(df):
    """Calculate profit for each region."""

    return (
        df.groupby("Region")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )


def profit_by_subcategory(df):
    """Calculate profit for each sub-category."""

    return (
        df.groupby("Sub-Category")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )
