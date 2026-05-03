import sqlite3
from pathlib import Path

DB_PATH = Path("data/local/gpr.db")
SCHEMA_PATH = Path("sql/schema/001_create_tables.sql")


def create_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")

        schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
        conn.executescript(schema_sql)

    print(f"Created SQLite database: {DB_PATH}")


if __name__ == "__main__":
    create_db()