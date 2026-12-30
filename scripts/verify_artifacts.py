"""Verify that WalmartCast dataset, trained model, and benchmark results load cleanly."""

import json
from pathlib import Path
import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
APP_DIR = ROOT / "app"

FEATURE_COLS = [
    "Store", "Holiday_Flag", "Temperature", "Fuel_Price",
    "CPI", "Unemployment", "Year", "Month", "WeekOfYear", "Quarter",
]


def main():
    """Run basic load and inference sanity checks on exported artifacts."""
    csv_path = APP_DIR / "Walmart.csv"
    model_path = APP_DIR / "model.joblib"
    results_path = APP_DIR / "results.json"

    df = pd.read_csv(csv_path, parse_dates=["Date"], dayfirst=True)
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["WeekOfYear"] = df["Date"].dt.isocalendar().week.astype(int)
    df["Quarter"] = df["Date"].dt.quarter

    model = joblib.load(model_path)
    sample_pred = float(model.predict(df[FEATURE_COLS].iloc[[0]])[0])

    with open(results_path, "r", encoding="utf-8") as f:
        results = json.load(f)

    assert len(df) > 0, "Dataset must not be empty"
    assert sample_pred > 0, "Sample prediction should be positive"
    assert "metrics" in results and len(results["metrics"]) > 0, "Results metrics missing"

    print(
        f"Artifacts OK: {len(df)} rows, "
        f"{len(results['metrics'])} metric records, "
        f"sample prediction=${sample_pred:,.2f}"
    )


if __name__ == "__main__":
    main()
