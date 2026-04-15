from fastapi import FastAPI, Depends, File, UploadFile, Form
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, Student, Teacher, Assignment, Comment
from schemas import StudentCreate, TeacherCreate, AssignmentCreate, CommentCreate
import os

# Create all tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI()

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Register student
@app.post("/students/")
def register_student(student: StudentCreate, db: Session = Depends(get_db)):
    db_student = Student(name=student.name, email=student.email)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


# PRegister teacher
@app.post("/teachers/")
def register_teacher(teacher: TeacherCreate, db: Session = Depends(get_db)):
    db_teacher = Teacher(name=teacher.name, email=teacher.email)
    db.add(db_teacher)
    db.commit()
    db.refresh(db_teacher)
    return db_teacher


# Submit assignment with file
@app.post("/assignments/")
def submit_assignment(
    student_name: str = Form(...),
    subject: str = Form(...),
    description: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Save file to disk
    file_path = f"uploads/{file.filename}"
    os.makedirs("uploads", exist_ok=True)
    
    with open(file_path, "wb") as f:
        contents = file.file.read()
        f.write(contents)
    
    # Create assignment record
    db_assignment = Assignment(
        student_name=student_name,
        subject=subject,
        description=description,
        filename=file.filename
    )
    db.add(db_assignment)
    db.commit()
    db.refresh(db_assignment)
    return db_assignment


# List all assignments
@app.get("/assignments/")
def list_assignments(db: Session = Depends(get_db)):
    assignments = db.query(Assignment).all()
    return assignments


# Get assignments from specific student
@app.get("/students/{name}/assignments/")
def get_student_assignments(name: str, db: Session = Depends(get_db)):
    assignments = db.query(Assignment).filter(Assignment.student_name == name).all()
    return assignments


# Add comment
@app.post("/assignments/{assignment_id}/comment")
def add_comment(
    assignment_id: int,
    comment_data: CommentCreate,
    db: Session = Depends(get_db)
):
    db_comment = Comment(
        assignment_id=assignment_id,
        teacher_name=comment_data.teacher_name,
        comment=comment_data.comment
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment
