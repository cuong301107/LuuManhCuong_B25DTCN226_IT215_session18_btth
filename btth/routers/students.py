from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import StudentDetail, CourseShort, DepartmentShort
from ..crud import get_student, get_student_enrollments

router = APIRouter()

@router.get("/students/{student_id}", response_model=StudentDetail)
def get_student_detail(student_id: int, db: Session = Depends(get_db)):
    student = get_student(db, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    enrollments = get_student_enrollments(db, student_id)
    courses = [CourseShort(id=e.course.id, name=e.course.name) for e in enrollments]
    department = DepartmentShort(id=student.department.id, name=student.department.name)
    return StudentDetail(
        id=student.id,
        full_name=student.full_name,
        status=student.status,
        department=department,
        courses=courses
    )
