## Database setup

This project uses a local SQLite database.

### Structure

- `db_setup.py` – creates the database and tables
- `sql/schema/001_create_tables.sql` – defines the schema
- `import_from_excel.py` – loads data from Excel into the database
- `data/local/gpr.db` – local database file (not tracked in Git)

### Setup

Create database:
python src/db/db_setup.py

Import data:
python src/db/import_from_excel.py

## Data

- `data/raw/` – original data (not tracked)
- `data/sample/` – small example data (can be tracked)
- `data/local/` – local DB (not tracked)