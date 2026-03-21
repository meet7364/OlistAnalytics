"""Database connection helper using SQLAlchemy.

Reads credentials from a .env file and exposes a single `get_engine()`
factory function for the rest of the project.
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

# Load .env from the project root (one level above src/)
_ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(_ENV_PATH)


def get_engine(database: str | None = None) -> Engine:
    """Create and return a SQLAlchemy engine for the Olist PostgreSQL database.

    Parameters
    ----------
    database : str | None
        Override the database name from .env.  Useful for connecting to
        the default ``postgres`` database when creating ``olist``.

    Returns
    -------
    sqlalchemy.engine.Engine
    """
    user = os.getenv("DB_USER", "postgres")
    password = os.getenv("DB_PASSWORD", "postgres")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    db_name = database or os.getenv("DB_NAME", "olist")

    url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db_name}"
    return create_engine(url, echo=False)
