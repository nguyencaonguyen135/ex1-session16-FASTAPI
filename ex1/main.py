from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
# Giả định Base đã được khai báo và import chính xác từ hệ thống của bạn
# from database import Base 

# 1. Bảng trung gian cho quan hệ Nhiều - Nhiều (Student - Course)
student_course = Table(
    "student_course", 
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)

# 2. Khai báo các Model đã sửa lỗi
class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    # ĐÃ SỬA: Đồng bộ ngược về thuộc tính quan hệ 'department' (thay vì cột khóa ngoại 'department_id')
    students = relationship("Student", back_populates="department")


class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    
    # Khóa ngoại và quan hệ 1 - N trỏ về Department (Hoàn toàn chính xác)
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="students")
    
    # ĐÃ SỬA: Thêm uselist=False để định nghĩa quan hệ 1 - 1 ở tầng ORM
    profile = relationship("Profile", back_populates="student", uselist=False)
    
    # ĐÃ SỬA: Thêm tham số secondary chỉ định bảng trung gian cho quan hệ N - N
    courses = relationship("Course", secondary=student_course, back_populates="students")


class Profile(Base):
    __tablename__ = "profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))
    
    # ĐÃ SỬA: Thêm unique=True để chặn việc tạo nhiều Profile cho cùng 1 Student ở tầng Database
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)
    student = relationship("Student", back_populates="profile")


class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    
    # ĐÃ SỬA: Thêm tham số secondary chỉ định bảng trung gian cho quan hệ N - N
    students = relationship("Student", secondary=student_course, back_populates="courses")