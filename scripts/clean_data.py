"""Clean the retail shopping extract and write an analysis-ready CSV."""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "customer_shopping_behavior.csv"
CLEAN_PATH = ROOT / "data" / "customer_behavior_cleaned.csv"

FREQUENCY_DAYS = {
    "Weekly": 7,
    "Fortnightly": 14,
    "Bi-Weekly": 14,
    "Monthly": 30,
    "Quarterly": 90,
    "Every 3 Months": 90,
    "Annually": 365,
}


def to_snake_case(name: str) -> str:
    text = name.strip().lower()
    text = text.replace("(", "_").replace(")", "_")
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return text.strip("_")


def load_raw(path: Path = RAW_PATH) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Raw dataset not found: {path}")
    return pd.read_csv(path)


def clean_customer_behavior(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()

    cleaned["Review Rating"] = cleaned.groupby("Category")["Review Rating"].transform(
        lambda s: s.fillna(s.median())
    )
    remaining_nulls = int(cleaned.isnull().sum().sum())
    if remaining_nulls:
        raise ValueError(f"Null values remain after imputation: {remaining_nulls}")

    cleaned.columns = [to_snake_case(col) for col in cleaned.columns]
    cleaned = cleaned.rename(
        columns={
            "purchase_amount_usd": "purchase_amount",
            "purchase_amount_(usd)": "purchase_amount",
        }
    )

    cleaned["age_group"] = pd.qcut(
        cleaned["age"],
        q=4,
        labels=["Young Adult", "Adult", "Middle-Aged", "Senior"],
    )

    cleaned["purchase_frequency_days"] = cleaned["frequency_of_purchases"].map(FREQUENCY_DAYS)
    if cleaned["purchase_frequency_days"].isna().any():
        unknown = sorted(cleaned.loc[cleaned["purchase_frequency_days"].isna(), "frequency_of_purchases"].unique())
        raise ValueError(f"Unmapped purchase frequencies: {unknown}")
    cleaned["purchase_frequency_days"] = cleaned["purchase_frequency_days"].astype(int)

    if (cleaned["discount_applied"] == cleaned["promo_code_used"]).all():
        cleaned = cleaned.drop(columns=["promo_code_used"])

    if cleaned.isnull().sum().sum() != 0:
        raise ValueError("Cleaned frame still contains null values.")

    return cleaned


def main() -> None:
    raw = load_raw()
    cleaned = clean_customer_behavior(raw)
    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(CLEAN_PATH, index=False)
    print(f"Wrote {len(cleaned):,} rows to {CLEAN_PATH}")
    print(f"Columns: {list(cleaned.columns)}")


if __name__ == "__main__":
    main()
