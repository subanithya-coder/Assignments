
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="My First Student API",
    description="Learning REST API development",
    version="1.0"
)

# Student data model
class Student(BaseModel):
    name: str
    age: int
    course: str


# Temporary storage
students = {
    1: {
        "id": 1,
        "name": "Arun",
        "age": 21,
        "course": "BCA"
    }
}


# GET
@app.get("/students")
def get_students():
    return list(students.values())


# GET by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    return students.get(student_id, {"error": "Student not found"})


# POST
@app.post("/students", status_code=201)
def add_student(student: Student):

    new_id = max(students.keys(), default=0) + 1

    new_student = {
        "id": new_id,
        **student.model_dump()
    }

    students[new_id] = new_student

    return new_student


# POST - Add multiple students
@app.post("/students/bulk", status_code=201)
def add_multiple_students(student_list: list[Student]):

    created_students = []

    for student in student_list:

        new_id = max(students.keys(), default=0) + 1

        new_student = {
            "id": new_id,
            **student.model_dump()
        }

        students[new_id] = new_student

        created_students.append(new_student)

    return {
        "message": "Students added successfully",
        "total_records": len(created_students),
        "students": created_students
    }



# PUT
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    if student_id not in students:
        return {"error": "Student not found"}

    students[student_id] = {
        "id": student_id,
        **student.model_dump()
    }

    return students[student_id]


# DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id not in students:
        return {"error": "Student not found"}

    return {
        "message": "Student deleted",
        "student": students.pop(student_id)
    }


