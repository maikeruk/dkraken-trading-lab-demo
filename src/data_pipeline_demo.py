from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "sample_market_data.csv"


def load_market_data(path: Path) -> pd.DataFrame:
    """Load demo OHLC market data from a CSV file."""
    df = pd.read_csv(path, parse_dates=["date"])

    required_columns = {"date", "pair", "open", "high", "low", "close", "volume"}
    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    return df.sort_values("date")


def add_demo_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Add simple demo indicators for portfolio presentation."""
    df = df.copy()
    df["daily_return_pct"] = df["close"].pct_change() * 100
    df["ma_3_close"] = df["close"].rolling(window=3).mean()
    return df


def print_summary(df: pd.DataFrame) -> None:
    """Print a small summary of the demo dataset."""
    latest_row = df.iloc[-1]

    print("Dkraken Trading Lab — Demo Data Pipeline")
    print("----------------------------------------")
    print(f"Rows loaded: {len(df)}")
    print(f"Trading pair: {latest_row['pair']}")
    print(f"Latest date: {latest_row['date'].date()}")
    print(f"Latest close: {latest_row['close']:.2f}")
    print()
    print(df)


def main() -> None:
    market_data = load_market_data(DATA_FILE)
    enriched_data = add_demo_indicators(market_data)
    print_summary(enriched_data)


if __name__ == "__main__":
    main()
