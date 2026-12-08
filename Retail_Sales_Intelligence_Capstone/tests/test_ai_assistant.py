
import pandas as pd
from src.ai_assistant import create_business_context, ask_ai


def sample_data():
    return pd.DataFrame({
        "Category": ["Technology", "Furniture", "Technology"],
        "Region": ["West", "East", "West"],
        "Sub-Category": ["Phones", "Chairs", "Copiers"],
        "Segment": ["Consumer", "Corporate", "Consumer"],
        "Sales": [500, 300, 200],
        "Profit": [100, -20, 80],
        "Quantity": [5, 3, 2]
    })


def test_create_business_context():

    df = sample_data()
    context = create_business_context(df)

    assert "Total Sales" in context
    assert "Total Profit" in context
    assert "Technology" in context
    assert "West" in context


def test_ai_assistant_response(monkeypatch):

    df = sample_data()

    def mock_chat(**kwargs):
        return {
            "message": {
                "content": "Technology has the highest sales."
            }
        }

    monkeypatch.setattr("src.ai_assistant.ollama.chat", mock_chat)

    response = ask_ai("Which category has the highest sales?", df)

    assert response == "Technology has the highest sales."


def test_ai_assistant_empty_dataset():

    df = pd.DataFrame()

    response = ask_ai("What are the total sales?", df)

    assert response == "The retail dataset is empty."
