import random
from pathlib import Path

import pandas as pd
import streamlit as st

from main import AssetResult, TICKER_CONFIG, build_asset_result, build_combined_report, train_model_and_return_estimator

# --- PAGE SETUP ---
st.set_page_config(page_title="Multi-Asset AI Risk Dashboard", page_icon="📈", layout="wide")

st.title("📊 Multi-Asset Stock and Sentiment Report")
st.markdown("Compare Apple, Tesla, and Microsoft with merged sentiment data, trend charts, and quick AI risk checks.")
st.markdown("---")

BASE_DIR = Path(__file__).resolve().parent
SUPPORTED_TICKERS = list(TICKER_CONFIG.keys())

# --- SIDEBAR INTERFACE ---
st.sidebar.header("🔧 Dashboard Controller")

# Multi-select dropdown for companies
selected_tickers = st.sidebar.multiselect(
    "Select Companies to Analyze",
    options=SUPPORTED_TICKERS,
    default=SUPPORTED_TICKERS,
)

lookback_years = st.sidebar.slider("Historical Data Range (Years)", min_value=1, max_value=3, value=1)


def load_or_build_asset(ticker: str, period: str, seed: int) -> AssetResult:
    """Load a generated dataset if available, otherwise rebuild it."""
    dataset_path = BASE_DIR / f"{ticker.lower()}_stock_sentiment_dataset.csv"
    if dataset_path.exists():
        dataset = pd.read_csv(dataset_path, parse_dates=["Date"])
        model, accuracy = train_model_and_return_estimator(dataset)
        return AssetResult(
            ticker=ticker,
            company=TICKER_CONFIG[ticker]["company"],
            dataset=dataset,
            model=model,
            accuracy=accuracy,
        )

    return build_asset_result(ticker=ticker, period=period, seed=seed)

# --- RUN BUTTON ---
if st.sidebar.button("Execute AI Analytics", type="primary"):
    if not selected_tickers:
        st.warning("Please select at least one stock ticker from the sidebar.")
    else:
        with st.spinner("Processing and joining the selected datasets..."):
            try:
                asset_results = [load_or_build_asset(ticker, f"{lookback_years}y", 42 + index) for index, ticker in enumerate(selected_tickers)]
                combined_report = build_combined_report(asset_results)
                combined_dataset = pd.concat([result.dataset for result in asset_results], ignore_index=True)

                st.subheader("Combined report")
                st.dataframe(combined_report, use_container_width=True)

                summary_col1, summary_col2, summary_col3 = st.columns(3)
                with summary_col1:
                    st.metric("Companies analyzed", len(asset_results))
                with summary_col2:
                    st.metric("Combined rows", f"{len(combined_dataset)}")
                with summary_col3:
                    st.metric("Average model accuracy", f"{combined_report['Model_Accuracy_Pct'].mean():.2f}%")

                st.markdown("### Joined dataset preview")
                preview_columns = ["Ticker", "Date", "Close", "Daily_Change_Pct", "headline", "headline_sentiment", "Volatile"]
                st.dataframe(combined_dataset[preview_columns].sort_values(["Ticker", "Date"]).tail(15), use_container_width=True)

                st.download_button(
                    "Download combined report CSV",
                    data=combined_report.to_csv(index=False),
                    file_name="stock_sentiment_report.csv",
                    mime="text/csv",
                )

                tabs = st.tabs([f"{result.ticker} - {result.company}" for result in asset_results])

                for tab, result in zip(tabs, asset_results, strict=False):
                    with tab:
                        stock_data = result.dataset.copy()

                        st.header(f"📈 {result.company} ({result.ticker})")
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric(label="Total Days Processed", value=f"{len(stock_data)} Days")
                        with col2:
                            st.metric(label="AI Predictive Accuracy", value=f"{result.accuracy * 100:.2f}%")

                        st.markdown("### 📉 Historical Closing Price Trend")
                        st.line_chart(stock_data.set_index("Date")[["Close"]])

                        st.markdown("### 🎭 Sentiment Score Progression Over Time")
                        st.area_chart(stock_data.set_index("Date")[["headline_sentiment"]])

                        st.markdown("### 📋 Deep-Dive Data Logs")
                        st.dataframe(
                            stock_data[["Date", "Close", "Daily_Change_Pct", "headline", "headline_sentiment", "Volatile"]].tail(5),
                            use_container_width=True,
                        )

                        st.markdown("---")
                        latest_sentiment = stock_data["headline_sentiment"].iloc[-1]
                        latest_change = stock_data["Daily_Change_Pct"].iloc[-1]
                        prediction = result.model.predict([[latest_sentiment, latest_change]])[0]

                        if prediction == 1:
                            st.error(f"⚠️ **AI Risk Verdict for {result.ticker}: HIGH RISK / EXPECTED VOLATILITY**")
                        else:
                            st.success(f"✅ **AI Risk Verdict for {result.ticker}: STABLE / LOW EXPECTED RISK**")

            except Exception as e:
                st.error(f"Error compiling dashboard metrics: {e}")