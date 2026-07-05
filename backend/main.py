from fastapi import FastAPI
from backend.database import engine, Base, SessionLocal
from fastapi.middleware.cors import CORSMiddleware
from backend import models
from backend import schemas

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Admission Form Processor Running Successfully"}

@app.post("/students")
def create_student(student: schemas.StudentCreate):

    db = SessionLocal()

    new_student = models.Student(
        name=student.name,
        age=student.age,
        email=student.email,
        phone=student.phone,
        course=student.course
    )

    db.add(new_student)
    db.commit()

    return {"message": "Student Added Successfully"}


@app.get("/students")
def get_students():

    db = SessionLocal()

    students = db.query(models.Student).all()

    return students