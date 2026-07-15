from sqlalchemy import select
from sqlalchemy.orm import Session
from .models import Student, Course, Enrollment

def get_student(db: Session, student_id: int):
    return db.execute(select(Student).where(Student.id == student_id)).scalar_one_or_none()

def get_course(db: Session, course_id: int):
    return db.execute(select(Course).where(Course.id == course_id)).scalar_one_or_none()

def get_student_enrollments(db: Session, student_id: int):
    return db.execute(select(Enrollment).where(Enrollment.student_id == student_id)).scalars().all()

def check_duplicate(db: Session, student_id: int, course_id: int):
    return db.execute(
        select(Enrollment).where(
            Enrollment.student_id == student_id,
            Enrollment.course_id == course_id
        )
    ).scalar_one_or_none()

def create_enrollment(db: Session, student_id: int, course_id: int):
    enrollment = Enrollment(student_id=student_id, course_id=course_id)
    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)
    return enrollment
