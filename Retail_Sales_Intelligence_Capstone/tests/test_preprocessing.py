
import pandas as pd
from src.preprocessing import clean_dataset


def test_clean_dataset_removes_duplicates():

    data = {
        "Order Date": ["11/08/2016", "11/08/2016"],
        "Region": ["West", "West"],
        "State": ["California", "California"],
        "Category": ["Furniture", "Furniture"],
        "Sub-Category": ["Chairs", "Chairs"],
        "Segment": ["Consumer", "Consumer"],
        "Sales": [100, 100],
        "Profit": [20, 20],
        "Quantity": [2, 2]
    }

    df = pd.DataFrame(data)

    cleaned_df = clean_dataset(df)

    assert len(cleaned_df) == 1
    assert not cleaned_df.duplicated().any()
    assert pd.api.types.is_datetime64_any_dtype(
        cleaned_df["Order Date"]
    )
