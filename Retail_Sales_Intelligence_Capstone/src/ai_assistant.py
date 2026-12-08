
import ollama
import pandas as pd

MODEL_NAME = "llama3.2:3b"


def create_business_context(df):

    # Sales by category
    category_sales = (
        df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    # Profit by region
    region_profit = (
        df.groupby("Region")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )

    # Profit by subcategory
    subcategory_profit = (
        df.groupby("Sub-Category")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )

    # Sales by customer segment
    segment_sales = (
        df.groupby("Segment")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    # Overall business metrics
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_quantity = df["Quantity"].sum()

    profit_margin = (
        (total_profit / total_sales) * 100
        if total_sales != 0 else 0
    )

    # Identify loss-making subcategories
    loss_making = subcategory_profit[
        subcategory_profit < 0
    ]

    context = f"""
    RETAIL SALES BUSINESS DATA

    Total Sales: {total_sales:.2f}
    Total Profit: {total_profit:.2f}
    Total Quantity Sold: {total_quantity}
    Profit Margin: {profit_margin:.2f}%

    SALES BY CATEGORY:
    {category_sales.to_string()}

    PROFIT BY REGION:
    {region_profit.to_string()}

    PROFIT BY SUBCATEGORY:
    {subcategory_profit.to_string()}

    SALES BY CUSTOMER SEGMENT:
    {segment_sales.to_string()}

    LOSS-MAKING SUBCATEGORIES:
    {loss_making.to_string()}

    """

    return context


def ask_ai(question, df):

    try:

        if df.empty:
            return "The retail dataset is empty."

        business_context = create_business_context(df)

        prompt = f"""
        You are an expert Retail Business Intelligence Assistant.

        Analyze the retail business data provided below.

        Rules:
        1. Use only the provided business data.
        2. Never invent numbers or facts.
        3. Explain insights in simple language.
        4. Identify business problems when relevant.
        5. Provide practical recommendations.
        6. If information is unavailable, clearly mention it.

        BUSINESS DATA:
        {business_context}

        USER QUESTION:
        {question}

        Provide a clear and useful answer.
        """

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as error:

        return f"AI Assistant Error: {str(error)}"
