import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))




from storage import initialize_database
from storage import update_student
from storage import get_student_by_id
initialize_database()
update_student(1, "r001","john paul", 24, "male", "john_paul@gmail.com")

student = get_student_by_id(1)
print(f'updatted student {student}')
