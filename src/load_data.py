"""Load all Olist CSV files into PostgreSQL.

This script is **idempotent** — safe to run multiple times. Each table is
dropped and re-created via ``if_exists='replace'``.

Usage
-----
    uv run python src/load_data.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from sqlalchemy import text

from db import get_engine

# ── CSV → table name mapping ──────────────────────────────────────────
CSV_TABLE_MAP: dict[str, str] = {
    "olist_orders_dataset.csv": "orders",
    "olist_order_items_dataset.csv": "order_items",
    "olist_order_payments_dataset.csv": "order_payments",
    "olist_order_reviews_dataset.csv": "order_reviews",
    "olist_customers_dataset.csv": "customers",
    "olist_products_dataset.csv": "products",
    "olist_sellers_dataset.csv": "sellers",
    "olist_product_category_name_translation.csv": "category_translation",
    "olist_geolocation_dataset.csv": "geolocation",
}

DATA_DIR = Path(__file__).resolve().parent.parent / "olist_data"


def _ensure_database_exists() -> None:
    """Create the ``olist`` database if it does not already exist."""
    engine = get_engine(database="postgres")
    with engine.connect() as conn:
        conn.execution_options(isolation_level="AUTOCOMMIT")
        result = conn.execute(
            text("SELECT 1 FROM pg_database WHERE datname = 'olist'")
        )
        if result.fetchone() is None:
            conn.execute(text("CREATE DATABASE olist"))
            print("✅ Database 'olist' created.")
        else:
            print("ℹ️  Database 'olist' already exists.")
    engine.dispose()


def load_all_csvs() -> None:
    """Read every Olist CSV and load it into the ``olist`` PostgreSQL database."""
    _ensure_database_exists()
    engine = get_engine()

    print("\n📦 Loading CSV files into PostgreSQL …\n")
    for csv_file, table_name in CSV_TABLE_MAP.items():
        csv_path = DATA_DIR / csv_file
        if not csv_path.exists():
            print(f"⚠️  {csv_file} not found — skipping.")
            continue

        df = pd.read_csv(csv_path)
        df.to_sql(table_name, engine, if_exists="replace", index=False)
        print(f"  ✔ {table_name:<25s} {len(df):>8,} rows")

    print("\n🎉 All tables loaded successfully!")
    engine.dispose()


if __name__ == "__main__":
    load_all_csvs()
