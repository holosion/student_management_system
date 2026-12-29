import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "student_management.db"

#creating a database connection
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("PRAGMA  foreign_keys = ON")
    return connection


#initialize the database
def initialize_database():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    connection = get_connection()
    schema_path = DATABASE_DIR / "schema.sql"

    with open(schema_path, "r", encoding="utf-8") as file:
        schema = file.read()
        connection.executescript(schema)
        connection.close()
        






