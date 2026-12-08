
# src/preprocessing.py

import pandas as pd

REQUIRED_COLUMNS = [
    "Order Date",
    "Region",
    "State",
    "Category",
    "Sub-Category",
    "Segment",
    "Sales",
    "Profit",
    "Quantity"
]


def clean_dataset(df):
    """Clean and validate the Superstore dataset."""

    # Work on a copy to preserve the original data
    df = df.copy()

    # 1. Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # 2. Remove duplicate records
    duplicate_count = df.duplicated().sum()
    df = df.drop_duplicates()

    print(f"Duplicate records removed: {duplicate_count}")

    # 3. Convert Order Date to datetime
    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        format="%m/%d/%Y",
        errors="coerce"
    )

    invalid_dates = df["Order Date"].isna().sum()

    if invalid_dates > 0:
        raise ValueError(
            f"Found {invalid_dates} invalid order dates."
        )

    # 4. Validate numerical columns
    numerical_columns = [
        "Sales",
        "Profit",
        "Quantity"
    ]

    for column in numerical_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    if df[numerical_columns].isna().any().any():
        raise ValueError(
            "Invalid or missing numerical values found."
        )

    # 5. Validate sales and quantity
    if (df["Sales"] < 0).any():
        raise ValueError("Negative sales values found.")

    if (df["Quantity"] <= 0).any():
        raise ValueError("Invalid quantity values found.")

    # Negative profit is allowed because transactions
    # can result in genuine business losses.

    # 6. Return cleaned data
    return df
