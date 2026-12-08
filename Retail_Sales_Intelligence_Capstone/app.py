
import streamlit as st
import pandas as pd

from src.ai_assistant import ask_ai
from src.data_loader import load_dataset


# Page configuration
st.set_page_config(
    page_title="Retail Sales Intelligence",
    page_icon="📊",
    layout="wide"
)


# Load dataset
@st.cache_data
def get_data():
    return load_dataset()


df = get_data()


# Dashboard title
st.title("📊 Retail Sales Intelligence Dashboard")

st.write(
    "Analyze retail sales, profit, products and customer segments."
)


# Calculate business KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)


# Display KPIs
st.header("Business Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Sales",
    f"${total_sales:,.2f}"
)

col2.metric(
    "Total Profit",
    f"${total_profit:,.2f}"
)

col3.metric(
    "Total Quantity",
    f"{total_quantity:,.0f}"
)

col4.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)


# Sales by Category
st.header("Sales by Category")

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(category_sales)


# Profit by Region
st.header("Profit by Region")

region_profit = (
    df.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(region_profit)


# Monthly Sales Trend
st.header("Monthly Sales Trend")

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = (
    df.groupby(pd.Grouper(key="Order Date", freq="MS"))["Sales"]
    .sum()
)

st.line_chart(monthly_sales)


# Customer Segment Analysis
st.header("Sales by Customer Segment")

segment_sales = (
    df.groupby("Segment")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(segment_sales)


# Product Analysis
st.header("Profit by Sub-Category")

subcategory_profit = (
    df.groupby("Sub-Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(subcategory_profit)


# Raw data
st.header("Explore Retail Dataset")

if st.checkbox("Show cleaned dataset"):

    st.dataframe(
        df,
        use_container_width=True
    )


# Footer
st.success("Retail Sales Intelligence Dashboard Loaded Successfully!")


# AI Business Intelligence Assistant

st.header("🤖 AI Business Intelligence Assistant")

user_question = st.text_input(
    "Ask a question about your retail sales data:"
)

if st.button("Ask AI"):
    if user_question:
        with st.spinner("AI is analysing your question..."):
            response = ask_ai(user_question, df)

        st.write("### AI Response")
        st.write(response)
    else:
        st.warning("Please enter a question.")


# AI Business Insights Report

st.header("📊 AI-Generated Business Insights")

if st.button("Generate Business Insights"):

    report_question = """
    Analyze the complete retail sales dataset.

    Provide a business intelligence report containing:

    1. Overall business performance.
    2. Best-performing product categories.
    3. Most profitable and least profitable regions.
    4. Loss-making product subcategories.
    5. Customer segment performance.
    6. Five practical recommendations to improve profitability.

    Use the actual dataset metrics.
    Explain the findings in simple language.
    Do not invent numbers or facts.
    """

    with st.spinner("Generating business insights..."):

        report = ask_ai(report_question, df)

    st.subheader("Business Intelligence Report")

    st.write(report)


# Download Cleaned Retail Dataset

st.header("📥 Download Retail Dataset")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Cleaned Dataset (CSV)",
    data=csv_data,
    file_name="cleaned_retail_sales.csv",
    mime="text/csv"
)
