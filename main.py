from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Student Marks API")

class Student(BaseModel):
    name: str
    marks: List[float]

def calculate_grade(avg):
    if avg >= 90: return "A+"
    elif avg >= 80: return "A"
    elif avg >= 70: return "B"
    elif avg >= 60: return "C"
    else: return "F"

@app.get("/")
def root():
    return {"message": "My API is working!"}

@app.post("/calculate")
def calculate_result(student: Student):
    avg = sum(student.marks) / len(student.marks)
    return {
        "name": student.name,
        "average": round(avg, 2),
        "grade": calculate_grade(avg),
        "passed": avg >= 50
    }