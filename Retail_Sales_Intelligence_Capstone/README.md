
# Retail Sales Intelligence Capstone

## Project Overview

The Retail Sales Intelligence Capstone is a Python-based
business intelligence application that analyzes retail sales
data and generates useful business insights using data analytics
and Artificial Intelligence.

The application uses Streamlit to provide an interactive
dashboard and Ollama to power a local AI business assistant.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Ollama
- Llama 3.2 (3B)

## Project Features

1. Data loading and cleaning
2. Business KPI analysis
3. Sales and profit visualizations
4. Monthly sales and profit trend analysis
5. Customer segment analysis
6. Product performance analysis
7. K-Means clustering
8. Anomaly detection using Isolation Forest
9. Interactive Streamlit dashboard
10. AI-powered business assistant
11. AI-generated business insights and recommendations
12. Cleaned dataset download

## Project Structure

Retail_Sales_Intelligence_Capstone/
│
├── data/
│   └── superstore_csv.csv
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── run_analytics.py
│   ├── visualizations.py
│   ├── trend_analysis.py
│   ├── customer_analysis.py
│   ├── product_analysis.py
│   ├── advanced_analytics.py
│   └── ai_assistant.py
│
├── app.py
├── requirements.txt
└── README.md

## Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Navigate to the project folder:

cd Retail_Sales_Intelligence_Capstone

Install dependencies:

python -m pip install -r requirements.txt

Install Ollama and download the model:

ollama pull llama3.2:3b

## Run the Application

Start Ollama, then execute:

python -m streamlit run app.py

Open the local URL displayed in the terminal.

## AI Assistant

The project uses Ollama with the Llama 3.2 model to answer
business questions using calculated retail sales metrics.

Users can ask questions about:

- Sales performance
- Profitability
- Product categories
- Regional performance
- Customer segments
- Business improvement recommendations

## Machine Learning

The project implements:

- K-Means clustering for grouping sales records
- Isolation Forest for detecting unusual records

## Dataset

The project uses a retail Superstore dataset containing
order dates, regions, states, product categories, customer
segments, sales, profit, and quantity.

## Author

Vendamani
