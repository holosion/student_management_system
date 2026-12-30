import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


from storage import initialize_database, get_all_students
initialize_database()

students = get_all_students()

for student in students:
    print(student)
