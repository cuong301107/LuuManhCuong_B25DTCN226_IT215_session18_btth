from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import EnrollmentCreate
from ..crud import get_student, get_course, check_duplicate, create_enrollment

router = APIRouter()

@router.post("/enrollments", status_code=201)
def enroll(payload: EnrollmentCreate, db: Session = Depends(get_db)):
    student = get_student(db, payload.student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    if student.status != "ACTIVE":
        raise HTTPException(status_code=400, detail="Student inactive")
    course = get_course(db, payload.course_id)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    if course.status != "OPEN":
        raise HTTPException(status_code=400, detail="Course closed")
    if check_duplicate(db, payload.student_id, payload.course_id):
        raise HTTPException(status_code=400, detail="Already enrolled")
    return create_enrollment(db, payload.student_id, payload.course_id)
