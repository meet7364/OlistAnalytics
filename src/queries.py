"""Run SQL analytics queries and return results as DataFrames.

Each public function reads its corresponding ``.sql`` file from the
``sql/`` directory, executes it against the ``olist`` database, and
returns a ``pandas.DataFrame``.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from sqlalchemy.engine import Engine

from db import get_engine

SQL_DIR = Path(__file__).resolve().parent.parent / "sql"


def _read_sql(filename: str, engine: Engine | None = None) -> pd.DataFrame:
    """Read and execute a SQL file, returning the result as a DataFrame.

    Parameters
    ----------
    filename : str
        Name of the ``.sql`` file inside ``sql/``.
    engine : Engine | None
        Optional SQLAlchemy engine.  If ``None``, a new engine is created.

    Returns
    -------
    pd.DataFrame
    """
    if engine is None:
        engine = get_engine()
    sql_text = (SQL_DIR / filename).read_text()
    return pd.read_sql(sql_text, engine)


def monthly_revenue(engine: Engine | None = None) -> pd.DataFrame:
    """Return monthly revenue trend for delivered orders."""
    return _read_sql("01_monthly_revenue.sql", engine)


def top_categories(engine: Engine | None = None) -> pd.DataFrame:
    """Return top 10 product categories by revenue."""
    return _read_sql("02_top_categories.sql", engine)


def delivery_delay_by_state(engine: Engine | None = None) -> pd.DataFrame:
    """Return average delivery delay (in days) per state."""
    return _read_sql("03_delivery_delay_by_state.sql", engine)


def repeat_customer_rate(engine: Engine | None = None) -> pd.DataFrame:
    """Return overall repeat-customer rate."""
    return _read_sql("04_repeat_customer_rate.sql", engine)


def review_vs_delivery(engine: Engine | None = None) -> pd.DataFrame:
    """Return average delivery time grouped by review score (1–5)."""
    return _read_sql("05_review_vs_delivery.sql", engine)
