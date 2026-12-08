
# src/data_loader.py

import pandas as pd
from pathlib import Path

from .preprocessing import clean_dataset

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_DIR / "data" / "superstore_csv.csv"


def load_dataset():
    """Load and clean the Superstore dataset."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    print("Original dataset shape:", df.shape)

    cleaned_df = clean_dataset(df)

    return cleaned_df


def inspect_dataset(df):
    """Display cleaned dataset information."""

    print("\n========== CLEANED DATASET ==========")

    print("\nFirst 5 records:")
    print(df.head())

    print("\nDataset shape:")
    print(df.shape)

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate records:")
    print(df.duplicated().sum())


if __name__ == "__main__":

    dataset = load_dataset()

    inspect_dataset(dataset)
