CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    hebrew_name TEXT,
    folder_path TEXT,
    rad_format TEXT,
    created_at TEXT,
    notes TEXT
);

CREATE TABLE IF NOT EXISTS slices_png (
    id INTEGER PRIMARY KEY,
    project_id INTEGER NOT NULL REFERENCES projects(id),
    slice_index INTEGER,
    slice_depth_m REAL NOT NULL,
    file_path TEXT,
    created_at TEXT,
    UNIQUE(project_id, slice_index)
);

CREATE TABLE IF NOT EXISTS segy_files (
    id INTEGER PRIMARY KEY,
    project_id INTEGER NOT NULL REFERENCES projects(id),
    swath_index INTEGER NOT NULL,
    file_path TEXT,
    created_at TEXT,
    UNIQUE(project_id, swath_index)
);
