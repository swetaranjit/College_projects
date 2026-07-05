"""Build stock-and-sentiment datasets for Apple, Tesla, and Microsoft.

This script downloads one year of daily stock price data with yfinance,
creates a small hardcoded set of realistic company-specific financial
headlines, calculates TextBlob sentiment for each headline, and randomly maps
the headline sentiment to the trading dates in the stock DataFrame.

The result is a clean merged dataset for each ticker plus a combined report
that can be exported to CSV or used as a starter table for machine learning
experiments.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd
import yfinance as yf
from textblob import TextBlob
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


TICKER_CONFIG: dict[str, dict[str, Any]] = {
    "AAPL": {
        "company": "Apple",
        "headlines": [
            "Apple reports stronger-than-expected iPhone demand in the holiday quarter",
            "Analysts raise Apple price targets after Services revenue beats forecasts",
            "Apple expands its buyback program as cash flow remains robust",
            "Supply chain concerns ease as Apple improves component availability",
            "Apple faces cautious outlook as smartphone market growth slows",
            "New Mac lineup drives early enthusiasm among consumers and reviewers",
            "Investors react positively to Apple's margin improvement in the latest earnings report",
            "Apple strengthens its position in premium devices despite macroeconomic pressure",
            "Weak demand in China creates uncertainty for Apple's near-term growth",
            "Apple introduces new AI features designed to improve the user experience",
            "Higher service subscriptions help Apple offset hardware sales pressure",
            "Apple's latest earnings suggest steady execution and disciplined cost control",
            "Market worries rise over regulatory scrutiny of Apple's App Store business",
            "Apple sees record upgrade activity following its newest product launch",
            "A softer consumer spending environment could slow Apple's revenue growth",
            "Apple's dividend increase signals confidence in long-term free cash flow",
            "Product delays weigh on sentiment as Apple shifts part of its roadmap",
            "Apple's ecosystem loyalty continues to support recurring revenue growth",
            "Supply constraints remain manageable as Apple improves production planning",
            "Wall Street remains divided on Apple after mixed quarterly guidance",
            "Apple reports SPECTACULAR and AMAZING iPhone demand, shares skyrocket",
            "Disastrous and terrible demand in China creates worst nightmare for Apple",
            "Analysts aggressively upgrade Apple price targets after massive earnings beat",
        ],
    },
    "TSLA": {
        "company": "Tesla",
        "headlines": [
            "Tesla delivery numbers beat Wall Street expectations in the latest quarter",
            "Concerns rise over global EV demand slowdown impacting Tesla",
            "Tesla unveils new autonomous driving software update",
            "Tesla margin pressure eases after production efficiency improves",
            "Analysts debate Tesla's growth outlook after mixed vehicle pricing trends",
            "Tesla expands charging network partnerships to support adoption",
            "Investors react positively to Tesla's strong energy storage growth",
            "Tesla faces scrutiny over aggressive discounting in a competitive market",
            "Strong battery innovation gives Tesla a strategic advantage",
            "Tesla reports resilient demand despite broader automotive uncertainty",
            "Supply chain normalization helps Tesla stabilize manufacturing output",
            "Tesla's earnings show improved cost discipline and operating leverage",
            "Market worries grow around Tesla's valuation after a volatile quarter",
            "Tesla records faster-than-expected progress in autonomous software testing",
            "Slower EV incentives could weigh on Tesla's near-term sales momentum",
            "Tesla's premium brand strength supports long-term investor optimism",
            "Production disruptions create short-term pressure on Tesla deliveries",
            "Tesla expands into new markets with a more aggressive product roadmap",
            "Rising competition in EVs challenges Tesla's market share leadership",
            "Tesla's latest update renews confidence in its technology roadmap",
            "Tesla reports spectacular demand and strong order growth",
            "Disappointing delivery guidance triggers a sharp Tesla selloff",
            "Tesla posts a solid earnings beat as margins improve",
        ],
    },
    "MSFT": {
        "company": "Microsoft",
        "headlines": [
            "Microsoft Azure growth accelerates amid enterprise demand",
            "Microsoft announces massive quarterly dividend increase",
            "Cybersecurity vulnerabilities cause minor slip in Microsoft shares",
            "Microsoft reports strong cloud revenue and healthy commercial bookings",
            "AI product adoption gives Microsoft a fresh growth catalyst",
            "Microsoft expands Copilot offerings across enterprise software",
            "Analysts lift Microsoft outlook after better-than-expected guidance",
            "Microsoft capital spending rises as cloud infrastructure demand remains high",
            "Enterprise software renewal strength supports Microsoft's recurring revenue",
            "Microsoft benefits from sustained demand for productivity and security tools",
            "Regulatory scrutiny creates uncertainty around Microsoft's platform strategy",
            "Microsoft's earnings highlight disciplined execution and durable margins",
            "Cloud competition pressures Microsoft to keep investing aggressively",
            "Microsoft sees strong traction in AI services across commercial accounts",
            "Slower PC market conditions weigh on parts of Microsoft's ecosystem",
            "Microsoft's platform ecosystem continues to support stable long-term growth",
            "Positive commentary on Azure consumption boosts investor sentiment",
            "Microsoft strengthens its position in enterprise technology markets",
            "Operational efficiency helps Microsoft offset higher infrastructure costs",
            "Microsoft reports steady demand despite macroeconomic caution",
            "Microsoft beats expectations and raises its outlook",
            "A disappointing software update creates short-term pressure for Microsoft",
            "Microsoft delivers strong margin expansion and renewed confidence",
        ],
    },
}

DEFAULT_OUTPUT_DIR = Path(".")


@dataclass(frozen=True)
class ScoredHeadline:
    headline: str
    sentiment_score: float


@dataclass(frozen=True)
class AssetResult:
    ticker: str
    company: str
    dataset: pd.DataFrame
    model: DecisionTreeClassifier
    accuracy: float


def get_stock_data(ticker: str = "AAPL", period: str = "1y") -> pd.DataFrame:
    """Download daily historical stock data for the requested ticker."""
    stock_data = yf.download(ticker, period=period, interval="1d", auto_adjust=False, progress=False)

    if stock_data.empty:
        raise ValueError(f"No stock data returned for {ticker}.")

    if isinstance(stock_data.columns, pd.MultiIndex):
        stock_data.columns = stock_data.columns.get_level_values(0)

    stock_data = stock_data.reset_index()
    stock_data["Date"] = pd.to_datetime(stock_data["Date"])
    return stock_data


def score_headlines(headlines: list[str]) -> list[ScoredHeadline]:
    """Calculate TextBlob polarity scores for each headline."""
    scored_headlines: list[ScoredHeadline] = []
    for headline in headlines:
        polarity = TextBlob(headline).sentiment.polarity
        scored_headlines.append(ScoredHeadline(headline=headline, sentiment_score=polarity))
    return scored_headlines


def map_sentiment_to_dates(
    stock_data: pd.DataFrame,
    scored_headlines: list[ScoredHeadline],
    seed: int = 42,
) -> pd.DataFrame:
    """Attach a randomly selected headline sentiment to each stock trading date."""
    if stock_data.empty:
        raise ValueError("Stock data is empty.")
    if not scored_headlines:
        raise ValueError("No headlines available for sentiment mapping.")

    random_generator = random.Random(seed)
    random_choices = [random_generator.choice(scored_headlines) for _ in range(len(stock_data))]

    sentiment_frame = pd.DataFrame(
        {
            "Date": stock_data["Date"],
            "headline": [item.headline for item in random_choices],
            "headline_sentiment": [item.sentiment_score for item in random_choices],
        }
    )

    merged = stock_data.merge(sentiment_frame, on="Date", how="left")
    merged["Date"] = pd.to_datetime(merged["Date"])
    return merged.sort_values("Date").reset_index(drop=True)


def add_volatility_target(dataset: pd.DataFrame) -> pd.DataFrame:
    """Create price-change features and a next-day volatility target."""
    enriched = dataset.copy()
    enriched["Daily_Change_Pct"] = enriched["Close"].pct_change() * 100
    enriched["Tomorrow_Change_Pct"] = enriched["Daily_Change_Pct"].shift(-1)
    enriched["Volatile"] = (enriched["Tomorrow_Change_Pct"].abs() > 2).astype(int)
    enriched = enriched.dropna(subset=["Daily_Change_Pct", "Tomorrow_Change_Pct"]).reset_index(drop=True)
    return enriched


def train_model(dataset: pd.DataFrame) -> float:
    """Train a DecisionTreeClassifier on sentiment and price-change features."""
    features = dataset[["headline_sentiment", "Daily_Change_Pct"]]
    target = dataset["Volatile"]

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.2,
        random_state=42,
        stratify=target,
    )
    model = DecisionTreeClassifier(random_state=42, max_depth=3)
    model.fit(x_train, y_train)

    predictions = model.predict(x_test)
    return accuracy_score(y_test, predictions)


def train_model_and_return_estimator(dataset: pd.DataFrame) -> tuple[DecisionTreeClassifier, float]:
    """Train a DecisionTreeClassifier and return the fitted estimator and accuracy."""
    features = dataset[["headline_sentiment", "Daily_Change_Pct"]]
    target = dataset["Volatile"]

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.2,
        random_state=42,
        stratify=target,
    )
    model = DecisionTreeClassifier(random_state=42, max_depth=3)
    model.fit(x_train, y_train)

    predictions = model.predict(x_test)
    return model, accuracy_score(y_test, predictions)


def build_dataset_for_ticker(ticker: str, period: str = "1y", seed: int = 42) -> pd.DataFrame:
    """Build a single ticker dataset from raw stock data and headlines."""
    ticker_config = TICKER_CONFIG.get(ticker)
    if ticker_config is None:
        raise ValueError(f"No headline configuration found for {ticker}.")

    stock_data = get_stock_data(ticker=ticker, period=period)
    scored_headlines = score_headlines(ticker_config["headlines"])
    dataset = map_sentiment_to_dates(stock_data, scored_headlines, seed=seed)
    dataset = add_volatility_target(dataset)
    dataset["Ticker"] = ticker
    dataset["Company"] = ticker_config["company"]
    return dataset


def build_asset_result(ticker: str, period: str = "1y", seed: int = 42) -> AssetResult:
    """Build the dataset and model artifacts for a ticker."""
    ticker_config = TICKER_CONFIG[ticker]
    dataset = build_dataset_for_ticker(ticker=ticker, period=period, seed=seed)
    model, accuracy = train_model_and_return_estimator(dataset)
    return AssetResult(
        ticker=ticker,
        company=ticker_config["company"],
        dataset=dataset,
        model=model,
        accuracy=accuracy,
    )


def build_combined_report(results: list[AssetResult]) -> pd.DataFrame:
    """Create a compact report across all generated ticker datasets."""
    rows: list[dict[str, Any]] = []
    for result in results:
        dataset = result.dataset
        rows.append(
            {
                "Ticker": result.ticker,
                "Company": result.company,
                "Rows": len(dataset),
                "Average_Close": round(float(dataset["Close"].mean()), 2),
                "Average_Sentiment": round(float(dataset["headline_sentiment"].mean()), 4),
                "Volatility_Rate_Pct": round(float(dataset["Volatile"].mean() * 100), 2),
                "Model_Accuracy_Pct": round(float(result.accuracy * 100), 2),
            }
        )
    return pd.DataFrame(rows)


def save_outputs(results: list[AssetResult], output_dir: Path = DEFAULT_OUTPUT_DIR) -> tuple[list[Path], Path, Path]:
    """Save each ticker dataset, the combined dataset, and the summary report."""
    output_dir.mkdir(parents=True, exist_ok=True)

    dataset_paths: list[Path] = []
    combined_frames = []
    for result in results:
        dataset_path = output_dir / f"{result.ticker.lower()}_stock_sentiment_dataset.csv"
        result.dataset.to_csv(dataset_path, index=False)
        dataset_paths.append(dataset_path)
        combined_frames.append(result.dataset)

    combined_dataset = pd.concat(combined_frames, ignore_index=True)
    combined_dataset_path = output_dir / "combined_stock_sentiment_dataset.csv"
    combined_dataset.to_csv(combined_dataset_path, index=False)

    report = build_combined_report(results)
    report_path = output_dir / "stock_sentiment_report.csv"
    report.to_csv(report_path, index=False)

    return dataset_paths, combined_dataset_path, report_path


def build_dataset() -> pd.DataFrame:
    """Backward-compatible helper that returns the Apple dataset."""
    return build_dataset_for_ticker("AAPL")


def build_all_assets(period: str = "1y") -> list[AssetResult]:
    """Build assets for every configured ticker."""
    results: list[AssetResult] = []
    for index, ticker in enumerate(TICKER_CONFIG):
        results.append(build_asset_result(ticker=ticker, period=period, seed=42 + index))
    return results


def main() -> None:
    results = build_all_assets()
    dataset_paths, combined_dataset_path, report_path = save_outputs(results)
    report = build_combined_report(results)

    print(report.to_string(index=False))
    print()
    for result, dataset_path in zip(results, dataset_paths, strict=False):
        print(f"Saved {result.ticker} dataset to {dataset_path}")
    print(f"Saved combined dataset to {combined_dataset_path}")
    print(f"Saved summary report to {report_path}")


if __name__ == "__main__":
    main()
