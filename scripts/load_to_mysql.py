"""Create the MySQL database and load the cleaned customer table idempotently."""

from __future__ import annotations

import os
from pathlib import Path
from urllib.parse import quote_plus

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parents[1]
CLEAN_PATH = ROOT / "data" / "customer_behavior_cleaned.csv"

load_dotenv(ROOT / ".env")


def mysql_settings() -> dict[str, str]:
    required = ["MYSQL_HOST", "MYSQL_PORT", "MYSQL_DATABASE", "MYSQL_USER", "MYSQL_PASSWORD"]
    missing = [key for key in required if os.getenv(key) is None]
    if missing:
        raise EnvironmentError(f"Missing environment variables: {', '.join(missing)}")
    return {
        "host": os.environ["MYSQL_HOST"],
        "port": os.environ["MYSQL_PORT"],
        "database": os.environ["MYSQL_DATABASE"],
        "user": os.environ["MYSQL_USER"],
        "password": os.environ["MYSQL_PASSWORD"],
    }


def server_engine(settings: dict[str, str]):
    password = quote_plus(settings["password"])
    url = (
        f"mysql+pymysql://{settings['user']}:{password}"
        f"@{settings['host']}:{settings['port']}/?charset=utf8mb4"
    )
    return create_engine(url, pool_pre_ping=True)


def database_engine(settings: dict[str, str]):
    password = quote_plus(settings["password"])
    url = (
        f"mysql+pymysql://{settings['user']}:{password}"
        f"@{settings['host']}:{settings['port']}/{settings['database']}?charset=utf8mb4"
    )
    return create_engine(url, pool_pre_ping=True)


def main() -> None:
    if not CLEAN_PATH.exists():
        raise FileNotFoundError(f"Cleaned dataset not found: {CLEAN_PATH}")

    settings = mysql_settings()
    frame = pd.read_csv(CLEAN_PATH)
    expected_rows = len(frame)

    with server_engine(settings).begin() as conn:
        conn.execute(
            text(
                f"CREATE DATABASE IF NOT EXISTS `{settings['database']}` "
                "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            )
        )

    engine = database_engine(settings)
    frame.to_sql("customer", engine, if_exists="replace", index=False, chunksize=500)

    with engine.connect() as conn:
        loaded_rows = conn.execute(text("SELECT COUNT(*) FROM customer")).scalar_one()

    if loaded_rows != expected_rows:
        raise AssertionError(f"Loaded {loaded_rows} rows, expected {expected_rows}")

    print(f"Loaded {loaded_rows:,} rows into {settings['database']}.customer")


if __name__ == "__main__":
    main()
