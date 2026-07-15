from pydantic import BaseModel
from typing import List

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int

class CourseShort(BaseModel):
    id: int
    name: str
    class Config:
        orm_mode = True

class DepartmentShort(BaseModel):
    id: int
    name: str
    class Config:
        orm_mode = True

class StudentDetail(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentShort
    courses: List[CourseShort]
    class Config:
        orm_mode = True
