import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from storage import initialize_database, get_student_by_id

initialize_database()

student = get_student_by_id(1)
if student:
    print('student found ')
else:
    print("student not found")
    