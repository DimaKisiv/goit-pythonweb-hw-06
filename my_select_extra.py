from sqlalchemy import select, func
from connect import SessionLocal
from models import Student, Group, Teacher, Subject, Grade

# EXTRA 1
def select_extra_1(teacher_name: str, student_name: str):
    with SessionLocal() as s:
        return (
            s.execute(
                select(func.avg(Grade.grade))
                .join(Subject, Subject.id == Grade.subject_id)
                .join(Teacher, Teacher.id == Subject.teacher_id)
                .join(Student, Student.id == Grade.student_id)
                .where(Teacher.full_name == teacher_name, Student.full_name == student_name)
            ).scalar_one_or_none()
        )

# EXTRA 2
def select_extra_2(group_name: str, subject_name: str):
    with SessionLocal() as s:
        last_dt = (
            select(func.max(Grade.graded_at))
            .join(Student, Student.id == Grade.student_id)
            .join(Group, Group.id == Student.group_id)
            .join(Subject, Subject.id == Grade.subject_id)
            .where(Group.name == group_name, Subject.name == subject_name)
            .scalar_subquery()
        )

        return (
            s.execute(
                select(Student.full_name, Grade.grade, Grade.graded_at)
                .join(Grade, Grade.student_id == Student.id)
                .join(Group, Group.id == Student.group_id)
                .join(Subject, Subject.id == Grade.subject_id)
                .where(
                    Group.name == group_name,
                    Subject.name == subject_name,
                    Grade.graded_at == last_dt
                )
                .order_by(Student.full_name)
            ).all()
        )
