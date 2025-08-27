import random
from datetime import datetime, timedelta
from faker import Faker
from sqlalchemy import select
from connect import SessionLocal
from models import Group, Teacher, Subject, Student, Grade

fake = Faker()

def run():
    with SessionLocal() as s:
        # groups
        groups = [Group(name=n) for n in ["G-101", "G-102", "G-103"]]
        s.add_all(groups)

        # teachers
        teachers = [Teacher(full_name=fake.name()) for _ in range(random.randint(3,5))]
        s.add_all(teachers)

        # subjects (5–8), assign random teacher
        subj_names = ["Math", "Physics", "Chemistry", "Biology", "History", "Literature", "Art", "Programming"]
        subjects = []
        for name in random.sample(subj_names, k=random.randint(5,8)):
            subjects.append(Subject(name=name, teacher=random.choice(teachers)))
        s.add_all(subjects)

        # students (30–50) into groups
        students = []
        for _ in range(random.randint(30,50)):
            students.append(Student(full_name=fake.name(), group=random.choice(groups)))
        s.add_all(students)
        s.flush()  # ids

        # grades per student: up to 20 across all subjects
        now = datetime.utcnow()
        grades = []
        for st in students:
            k = random.randint(10,20)
            for _ in range(k):
                subj = random.choice(subjects)
                when = now - timedelta(days=random.randint(0,180))
                grades.append(Grade(student=st, subject=subj, grade=random.randint(50,100), graded_at=when))
        s.add_all(grades)
        s.commit()

if __name__ == "__main__":
    run()
