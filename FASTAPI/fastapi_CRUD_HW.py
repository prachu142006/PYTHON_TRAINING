from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#define student model
class Student(BaseModel):
    roll_no : int
    name : str
    std : int
    marks : float

#Temporary storage using list
students = []

#CREATE 
@app.post("/students/")
async def create_student(student: Student):
    students.append(student)
    return {"message": "Student added successfully", "student":student}


#READ - get all students
@app.get("/students/")
async def read_students():
    return students


#READ - get student ny roll number
@app.get("/students/{roll_no}")
async def read_student(roll_no:int):
    for student in students:
        if student.roll_no == roll_no:
            return student
    return {"error": "Student not found"}


#UPDATE 
@app.put("/students/{roll_no}")
async def update_student(roll_no: int,updated_student:Student):
    for index, student in enumerate(students):
        if student.roll_no == roll_no:
            students[index] = updated_student
            return {
                "message":"Student updated successfully",
                "student": updated_student
            }
        return {"error": "Student not found"}


#DELETE
@app.delete("/students/{roll_no}")
async def delete_student(roll_no: int):
  for index,student in enumerate(students):
      if student.roll_no == roll_no:
          deleted_student = students.pop(index)
          return{
              "message" : "Student deleted successfully",
              "student" : deleted_student 
          }

      return {"error" : "Student not found"}