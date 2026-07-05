# Multi-Asset Stock Sentiment Dataset Project

This project builds simple machine learning datasets from Apple (AAPL), Tesla (TSLA), and Microsoft (MSFT) stock data plus headline sentiment. It is designed as a student-friendly portfolio project that shows how to combine financial time series data with natural language sentiment features in a clean Pandas workflow.

## Project Overview

The script downloads one year of daily AAPL, TSLA, and MSFT price data with `yfinance`, creates a small set of realistic company-specific financial headlines, scores each headline with `TextBlob`, and randomly maps those sentiment scores to trading dates. After that, it creates a binary target column called `Volatile` and trains a `DecisionTreeClassifier` to predict whether a trading day was volatile.

The final output is three merged datasets saved as `aapl_stock_sentiment_dataset.csv`, `tsla_stock_sentiment_dataset.csv`, and `msft_stock_sentiment_dataset.csv`, plus a combined dataset `combined_stock_sentiment_dataset.csv` and a summary report `stock_sentiment_report.csv`.

## Tech Stack

- Python
- Pandas
- yfinance
- TextBlob
- scikit-learn

## Data Pipeline

1. Download daily AAPL, TSLA, and MSFT stock data for the last year with `yfinance`.
2. Prepare hardcoded lists of realistic company-related financial headlines.
3. Use `TextBlob` to calculate a sentiment polarity score for each headline.
4. Randomly assign one headline sentiment value to each trading date in the stock data.
5. Create the `Volatile` target column, where `1` means the daily close-to-close price change was greater than 2% in absolute value and `0` means it was not.
6. Split each dataset into training and testing sets.
7. Train a `DecisionTreeClassifier` using the sentiment score and daily price change as features.
8. Evaluate the model and print a combined summary report.

## How to Interpret the Accuracy

The accuracy score shows the percentage of test rows the model classified correctly. For example, an accuracy of `0.70` means the model made the correct prediction on 70% of the test data.

Because this project uses a very small feature set and randomly mapped sentiment values, the accuracy should be treated as a learning result rather than a production-grade forecast. A higher score suggests the model found some pattern in the data, but it does not prove that sentiment alone is enough to predict market volatility.

## Files

- `main.py` - main script that builds the datasets, trains the models, and prints the summary report.
- `gui_app.py` - Streamlit dashboard that merges the generated CSV files into a single report.
- `requirements.txt` - dependency list for running the project.
- `aapl_stock_sentiment_dataset.csv` - generated output dataset.
- `tsla_stock_sentiment_dataset.csv` - generated Tesla output dataset.
- `msft_stock_sentiment_dataset.csv` - generated Microsoft output dataset.
- `combined_stock_sentiment_dataset.csv` - merged dataset with all tickers.
- `stock_sentiment_report.csv` - compact summary report across all tickers.

## Setup

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
streamlit run gui_app.py
```

## Notes

- The headlines are hardcoded for simplicity and reproducibility.
- The sentiment scores are mapped randomly to dates, so this project is best suited for a portfolio demo or a beginner machine learning exercise.
- If you want to improve the model later, you could add more features such as volume, moving averages, or real news sentiment aligned by date.
