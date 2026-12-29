import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))



from storage import initialize_database, add_student

initialize_database()

#register a student
student_id = add_student(
    "reg001","Akena jonathan", 21, "male", "akenajonathan24@gmail.com"

)
print("student registerd successfully")
print(f"studentid:{student_id}")
