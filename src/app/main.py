from fastapi import FastAPI, Body
from pydantic import BaseModel


app = FastAPI()


students = [
    {"id": 1, "name": "Akena", "age": 25},
    {"id":2, "name": "John", "age":22},
    {"id":3, "name":"Peter", "age":24},]

class Student(BaseModel):
    id: int
    name:str
    age:int

@app.get("/students")
def get_students():
    return students

@app.get("/students/count")
def count_students():
    return {"message": len(students)}

@app.post("/students")
def create_student(student: Student):
    students.append(student.model_dump())
    return {"message":"student was created successfully"}


