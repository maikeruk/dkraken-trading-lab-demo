from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "sample_market_data.csv"


def generate_demo_signals(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate simple demo trading signals.

    This is intentionally basic and public-safe.
    It is not the private production strategy.
    """
    df = df.copy()
    df["ma_3_close"] = df["close"].rolling(window=3).mean()

    df["signal"] = "hold"
    df.loc[df["close"] > df["ma_3_close"], "signal"] = "watch_strength"
    df.loc[df["close"] < df["ma_3_close"], "signal"] = "watch_weakness"

    return df


def main() -> None:
    df = pd.read_csv(DATA_FILE, parse_dates=["date"])
    signals = generate_demo_signals(df)

    print("Dkraken Trading Lab — Demo Strategy Signals")
    print("-------------------------------------------")
    print(signals[["date", "pair", "close", "ma_3_close", "signal"]])


if __name__ == "__main__":
    main()
