from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)

class Teacher(Base):
    __tablename__ = "teachers"
    
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)


class Assignment(Base):
    __tablename__ = "assignments"
    
    id = Column(Integer, primary_key=True)
    student_name= Column(String)
    subject= Column(String)
    description= Column(String)
    filename= Column(String)


class Comment(Base):
    __tablename__ = "comments"
    
    id = Column(Integer, primary_key=True)
    assignment_id = Column(Integer, ForeignKey("assignments.id"))
    teacher_name = Column(String)
    comment = Column(String)