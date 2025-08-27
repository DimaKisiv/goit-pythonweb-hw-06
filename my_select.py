from sqlalchemy import select, func, desc
from connect import SessionLocal
from models import Student, Group, Teacher, Subject, Grade

# 1) Top 5 students by avg grade
def select_1():
    with SessionLocal() as s:
        q = (
            s.execute(
                select(Student.id, Student.full_name, func.avg(Grade.grade).label("avg_grade"))
                .join(Grade, Grade.student_id == Student.id)
                .group_by(Student.id, Student.full_name)
                .order_by(desc("avg_grade"))
                .limit(5)
            ).all()
        )
        return q

# 2) Best student on a given subject (by subject name)
def select_2(subject_name: str):
    with SessionLocal() as s:
        q = (
            s.execute(
                select(Student.id, Student.full_name, func.avg(Grade.grade).label("avg_grade"))
                .join(Grade, Grade.student_id == Student.id)
                .join(Subject, Subject.id == Grade.subject_id)
                .where(Subject.name == subject_name)
                .group_by(Student.id, Student.full_name)
                .order_by(desc("avg_grade"))
                .limit(1)
            ).first()
        )
        return q

# 3) Avg grade per group for a given subject
def select_3(subject_name: str):
    with SessionLocal() as s:
        q = (
            s.execute(
                select(Group.name, func.avg(Grade.grade).label("avg_grade"))
                .join(Student, Student.group_id == Group.id)
                .join(Grade, Grade.student_id == Student.id)
                .join(Subject, Subject.id == Grade.subject_id)
                .where(Subject.name == subject_name)
                .group_by(Group.name)
                .order_by(Group.name)
            ).all()
        )
        return q

# 4) Overall avg grade
def select_4():
    with SessionLocal() as s:
        q = s.execute(select(func.avg(Grade.grade))).scalar_one()
        return q

# 5) Courses taught by a given teacher
def select_5(teacher_name: str):
    with SessionLocal() as s:
        q = (
            s.execute(
                select(Subject.name)
                .join(Teacher, Teacher.id == Subject.teacher_id)
                .where(Teacher.full_name == teacher_name)
                .order_by(Subject.name)
            ).scalars().all()
        )
        return q

# 6) Students in a given group
def select_6(group_name: str):
    with SessionLocal() as s:
        q = (
            s.execute(
                select(Student.full_name)
                .join(Group, Group.id == Student.group_id)
                .where(Group.name == group_name)
                .order_by(Student.full_name)
            ).scalars().all()
        )
        return q

# 7) Grades of students in a group for a given subject
def select_7(group_name: str, subject_name: str):
    with SessionLocal() as s:
        q = (
            s.execute(
                select(Student.full_name, Grade.grade, Grade.graded_at)
                .join(Grade, Grade.student_id == Student.id)
                .join(Group, Group.id == Student.group_id)
                .join(Subject, Subject.id == Grade.subject_id)
                .where(Group.name == group_name, Subject.name == subject_name)
                .order_by(Student.full_name, Grade.graded_at)
            ).all()
        )
        return q

# 8) Avg grade that a given teacher gives (across his subjects)
def select_8(teacher_name: str):
    with SessionLocal() as s:
        q = (
            s.execute(
                select(func.avg(Grade.grade))
                .join(Subject, Subject.id == Grade.subject_id)
                .join(Teacher, Teacher.id == Subject.teacher_id)
                .where(Teacher.full_name == teacher_name)
            ).scalar_one_or_none()
        )
        return q

# 9) Courses a given student attends
def select_9(student_name: str):
    with SessionLocal() as s:
        q = (
            s.execute(
                select(Subject.name).distinct()
                .join(Grade, Grade.subject_id == Subject.id)
                .join(Student, Student.id == Grade.student_id)
                .where(Student.full_name == student_name)
                .order_by(Subject.name)
            ).scalars().all()
        )
        return q

# 10) Courses of a given student taught by a given teacher
def select_10(student_name: str, teacher_name: str):
    with SessionLocal() as s:
        q = (
            s.execute(
                select(Subject.name).distinct()
                .join(Grade, Grade.subject_id == Subject.id)
                .join(Student, Student.id == Grade.student_id)
                .join(Teacher, Teacher.id == Subject.teacher_id)
                .where(Student.full_name == student_name, Teacher.full_name == teacher_name)
                .order_by(Subject.name)
            ).scalars().all()
        )
        return q
