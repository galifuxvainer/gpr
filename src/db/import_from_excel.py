import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]

DB_PATH = BASE_DIR / "data/local/gpr.db"
EXCEL_PATH = BASE_DIR / "data/sample/mock_gpr.xlsx"


def import_from_excel():
    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DB_PATH}. Run python src/db/db_setup.py first."
        )

    if not EXCEL_PATH.exists():
        raise FileNotFoundError(f"Excel file not found: {EXCEL_PATH}")

    with sqlite3.connect(DB_PATH) as conn:
        projects_df = pd.read_excel(EXCEL_PATH, sheet_name="Projects")
        projects_df.to_sql("projects", conn, if_exists="append", index=False)

        slices_df = pd.read_excel(EXCEL_PATH, sheet_name="Slices")
        slices_df.to_sql("slices_png", conn, if_exists="append", index=False)

        segy_df = pd.read_excel(EXCEL_PATH, sheet_name="Segy_files")
        segy_df.to_sql("segy_files", conn, if_exists="append", index=False)

    print("Data imported successfully")


if __name__ == "__main__":
    import_from_excel()