from sqlalchemy import select
from connect import SessionLocal
from models import Teacher, Student, Group, Subject
from my_select_extra import select_extra_1, select_extra_2

def get_one(model):
    with SessionLocal() as s:
        return s.execute(select(model)).scalars().first()

def run_extra_selects():
    teacher = get_one(Teacher)
    student = get_one(Student)
    group = get_one(Group)
    subject = get_one(Subject)

    teacher_name = teacher.full_name if teacher else "N/A"
    student_name = student.full_name if student else "N/A"
    group_name = group.name if group else "N/A"
    subject_name = subject.name if subject else "N/A"

    print(f"\nEXTRA 1) Avg grade teacher '{teacher_name}' gives to student '{student_name}'")
    print(select_extra_1(teacher_name, student_name))

    print(f"\nEXTRA 2) Last-lesson grades in group '{group_name}' for subject '{subject_name}'")
    print(select_extra_2(group_name, subject_name))
