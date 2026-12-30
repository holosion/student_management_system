import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from storage import initialize_database, delete_student, get_student_by_id

initialize_database()

deleted = delete_student(1)
if deleted and get_student_by_id(1) is None:
    print("student has successfully been removed")
else:
    print("student not found")

