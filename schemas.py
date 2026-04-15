from pydantic import BaseModel


class StudentCreate(BaseModel):
    name: str
    email: str


class TeacherCreate(BaseModel):
    name: str
    email: str


class AssignmentCreate(BaseModel):
    student_name: str
    subject: str
    description: str


class CommentCreate(BaseModel):
    teacher_name: str
    comment: str