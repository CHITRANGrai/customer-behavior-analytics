"""Assert the cleaned customer extract matches the required preparation rules."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "customer_shopping_behavior.csv"
CLEAN_PATH = ROOT / "data" / "customer_behavior_cleaned.csv"

EXPECTED_COLUMNS = [
    "customer_id",
    "age",
    "gender",
    "item_purchased",
    "category",
    "purchase_amount",
    "location",
    "size",
    "color",
    "season",
    "review_rating",
    "subscription_status",
    "shipping_type",
    "discount_applied",
    "previous_purchases",
    "payment_method",
    "frequency_of_purchases",
    "age_group",
    "purchase_frequency_days",
]

FREQUENCY_DAYS = {
    "Weekly": 7,
    "Fortnightly": 14,
    "Bi-Weekly": 14,
    "Monthly": 30,
    "Quarterly": 90,
    "Every 3 Months": 90,
    "Annually": 365,
}


def main() -> None:
    if not RAW_PATH.exists():
        raise FileNotFoundError(f"Raw dataset not found: {RAW_PATH}")
    if not CLEAN_PATH.exists():
        raise FileNotFoundError(f"Cleaned dataset not found: {CLEAN_PATH}")

    raw = pd.read_csv(RAW_PATH)
    cleaned = pd.read_csv(CLEAN_PATH)

    if len(raw) != 3900 or len(cleaned) != 3900:
        raise AssertionError(f"Expected 3,900 rows, found raw={len(raw)} cleaned={len(cleaned)}")

    if list(cleaned.columns) != EXPECTED_COLUMNS:
        raise AssertionError(f"Unexpected cleaned columns: {list(cleaned.columns)}")

    nulls = int(cleaned.isnull().sum().sum())
    if nulls:
        raise AssertionError(f"Cleaned dataset still has {nulls} null values")

    if "promo_code_used" in cleaned.columns:
        raise AssertionError("promo_code_used should be dropped when it matches discount_applied")

    expected_groups = {"Young Adult", "Adult", "Middle-Aged", "Senior"}
    actual_groups = set(cleaned["age_group"].dropna().unique())
    if actual_groups != expected_groups:
        raise AssertionError(f"Unexpected age_group values: {sorted(actual_groups)}")

    mapped = cleaned["frequency_of_purchases"].map(FREQUENCY_DAYS)
    if mapped.isna().any() or not (mapped.astype(int) == cleaned["purchase_frequency_days"]).all():
        raise AssertionError("purchase_frequency_days does not match the required frequency map")

    print(f"Raw rows: {len(raw):,}")
    print(f"Cleaned rows: {len(cleaned):,}")
    print(f"Cleaned columns: {len(cleaned.columns)}")
    print(f"Null values: {nulls}")
    print(f"Average purchase amount: {cleaned['purchase_amount'].mean():.2f}")
    print(f"Average review rating: {cleaned['review_rating'].mean():.2f}")
    print("Cleaned dataset checks passed.")


if __name__ == "__main__":
    main()
