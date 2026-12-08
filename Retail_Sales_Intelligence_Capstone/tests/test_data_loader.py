
from src.data_loader import load_dataset


def test_load_dataset():

    df = load_dataset()

    assert df is not None
    assert not df.empty

    expected_columns = [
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

    for column in expected_columns:
        assert column in df.columns

    assert len(df) == 9992
