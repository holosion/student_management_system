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


def add_student(registration_number, full_name, age, gender, email):
    connection= get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO students (registration_number, full_name, age, gender, email)
        VALUES (?, ?, ?, ?, ?)
        
        """,
        (registration_number, full_name, age, gender, email))

    connection.commit()
    connection.close()
    return cursor.lastrowid


def get_all_students():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
            SELECT * FROM students ORDER BY id
            """
    )
    students = cursor.fetchall()
    connection.close()
    return students

def get_student_by_id(student_id):
    connection =get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """SELECT * FROM students WHERE id = ?""",
        (student_id,),
    )

    student =cursor.fetchone()
    connection.close()
    return student

#fucntion for updating students records
def update_student(id,registration_number, full_name, age, gender, email):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""UPDATE students SET full_name=?, age=?, gender=? , email=?
    WHERE id= ?""",
    (full_name, age, gender, email, id))
    connection.commit()
    connection.close()


def delete_student(student_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """DELETE FROM students WHERE id = ?""",
        (student_id,),
    )
    deleted = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return deleted

















