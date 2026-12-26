"""Run the MySQL business queries and confirm the verified headline results."""

from __future__ import annotations

import os
from pathlib import Path

import pymysql
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
SQL_PATH = ROOT / "sql" / "business_queries.sql"

load_dotenv(ROOT / ".env")


def mysql_connection():
    required = ["MYSQL_HOST", "MYSQL_PORT", "MYSQL_DATABASE", "MYSQL_USER", "MYSQL_PASSWORD"]
    missing = [key for key in required if os.getenv(key) is None]
    if missing:
        raise EnvironmentError(f"Missing environment variables: {', '.join(missing)}")
    return pymysql.connect(
        host=os.environ["MYSQL_HOST"],
        port=int(os.environ["MYSQL_PORT"]),
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        database=os.environ["MYSQL_DATABASE"],
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )


def split_statements(sql_text: str) -> list[str]:
    statements: list[str] = []
    current: list[str] = []
    for line in sql_text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("--"):
            continue
        current.append(line)
        if stripped.endswith(";"):
            statements.append("\n".join(current).rstrip(";").strip())
            current = []
    if current:
        statements.append("\n".join(current).strip())
    return [statement for statement in statements if statement]


def fetch_all(cursor, sql: str) -> list[dict]:
    cursor.execute(sql)
    if cursor.description is None:
        return []
    return list(cursor.fetchall())


def main() -> None:
    if not SQL_PATH.exists():
        raise FileNotFoundError(f"SQL file not found: {SQL_PATH}")

    statements = split_statements(SQL_PATH.read_text(encoding="utf-8"))
    select_statements = [sql for sql in statements if sql.lstrip().upper().startswith(("SELECT", "WITH"))]
    if len(select_statements) != 10:
        raise AssertionError(f"Expected 10 business queries, found {len(select_statements)}")

    with mysql_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) AS row_count FROM customer")
            row_count = int(cursor.fetchone()["row_count"])
            if row_count != 3900:
                raise AssertionError(f"Expected 3,900 customer rows, found {row_count}")

            results = [fetch_all(cursor, sql) for sql in select_statements]

    gender = {row["gender"]: int(row["total_revenue"]) for row in results[0]}
    if gender.get("Male") != 157890 or gender.get("Female") != 75191:
        raise AssertionError(f"Unexpected gender revenue: {gender}")

    if len(results[1]) != 839:
        raise AssertionError(f"Expected 839 high-value discounted purchases, found {len(results[1])}")

    top_rated = results[2][0]
    if top_rated["item_purchased"] != "Gloves" or float(top_rated["avg_review_rating"]) != 3.86:
        raise AssertionError(f"Unexpected top rated product: {top_rated}")

    shipping = {row["shipping_type"]: float(row["avg_purchase_amount"]) for row in results[3]}
    if shipping.get("Express") != 60.48 or shipping.get("Standard") != 58.46:
        raise AssertionError(f"Unexpected shipping averages: {shipping}")

    subscription = {row["subscription_status"]: row for row in results[4]}
    if int(subscription["Yes"]["customer_count"]) != 1053 or int(subscription["No"]["customer_count"]) != 2847:
        raise AssertionError(f"Unexpected subscription counts: {subscription}")

    if results[5][0]["item_purchased"] != "Hat" or float(results[5][0]["discount_rate_pct"]) != 50.00:
        raise AssertionError(f"Unexpected top discount rate: {results[5][0]}")

    segments = {row["customer_segment"]: int(row["customer_count"]) for row in results[6]}
    if segments != {"New": 83, "Returning": 701, "Loyal": 3116}:
        raise AssertionError(f"Unexpected customer segments: {segments}")

    if len(results[7]) != 11:
        raise AssertionError(f"Expected 11 ranked category products, found {len(results[7])}")

    repeat = {row["subscription_status"]: int(row["repeat_buyer_count"]) for row in results[8]}
    if repeat.get("No") != 2518 or repeat.get("Yes") != 958:
        raise AssertionError(f"Unexpected repeat-buyer counts: {repeat}")

    if results[9][0]["age_group"] != "Young Adult" or int(results[9][0]["total_revenue"]) != 62143:
        raise AssertionError(f"Unexpected leading age group: {results[9][0]}")

    print(f"Customer rows: {row_count:,}")
    print(f"Business queries executed: {len(select_statements)}")
    print("Male revenue: 157890")
    print("Female revenue: 75191")
    print("High-value discounted purchases: 839")
    print("MySQL business query checks passed.")


if __name__ == "__main__":
    main()
