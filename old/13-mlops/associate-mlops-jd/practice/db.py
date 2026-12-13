"""Load the two CSVs into an in-memory SQLite database.

Used by lesson 02 practice and solution. Same idea as loading Delta tables later:
raw files in, tables out, SQL on top.
"""

from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine

DATA = Path(__file__).parent.parent / "data"


def build_db(echo: bool = False):
    """Return a SQLAlchemy engine that keeps the database in memory."""
    engine = create_engine("sqlite:///:memory:", echo=echo)
    students = pd.read_csv(DATA / "students.csv")
    payments = pd.read_csv(DATA / "payments.csv")
    students.to_sql("students", engine, index=False, if_exists="replace")
    payments.to_sql("payments", engine, index=False, if_exists="replace")
    return engine


def q(engine, sql: str):
    """Run a query, return a list of tuples."""
    with engine.connect() as conn:
        from sqlalchemy import text

        return conn.execute(text(sql)).fetchall()
