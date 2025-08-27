import argparse
from connect import SessionLocal
from models import Teacher, Group, Student, Subject, Grade
from sqlalchemy import select

# ==== Teacher CRUD ====
def create_teacher(name):
    with SessionLocal() as s:
        obj = Teacher(full_name=name)
        s.add(obj)
        s.commit()
        print(f"Teacher created: {obj.id} {obj.full_name}")

def list_teachers():
    with SessionLocal() as s:
        for t in s.execute(select(Teacher)).scalars():
            print(f"{t.id}: {t.full_name}")

def update_teacher(id, name):
    with SessionLocal() as s:
        obj = s.get(Teacher, id)
        if not obj:
            print("Teacher not found")
            return
        obj.full_name = name
        s.commit()
        print(f"Teacher updated: {obj.id} {obj.full_name}")

def remove_teacher(id):
    with SessionLocal() as s:
        obj = s.get(Teacher, id)
        if not obj:
            print("Teacher not found")
            return
        s.delete(obj)
        s.commit()
        print(f"Teacher removed: {id}")


# ==== Group CRUD ====
def create_group(name):
    with SessionLocal() as s:
        obj = Group(name=name)
        s.add(obj)
        s.commit()
        print(f"Group created: {obj.id} {obj.name}")

def list_groups():
    with SessionLocal() as s:
        for g in s.execute(select(Group)).scalars():
            print(f"{g.id}: {g.name}")

def update_group(id, name):
    with SessionLocal() as s:
        obj = s.get(Group, id)
        if not obj:
            print("Group not found")
            return
        obj.name = name
        s.commit()
        print(f"Group updated: {obj.id} {obj.name}")

def remove_group(id):
    with SessionLocal() as s:
        obj = s.get(Group, id)
        if not obj:
            print("Group not found")
            return
        s.delete(obj)
        s.commit()
        print(f"Group removed: {id}")


# ==== Student CRUD ====
def create_student(name, group_id=None):
    with SessionLocal() as s:
        obj = Student(full_name=name, group_id=group_id)
        s.add(obj)
        s.commit()
        print(f"Student created: {obj.id} {obj.full_name} (group_id={obj.group_id})")

def list_students():
    with SessionLocal() as s:
        for st in s.execute(select(Student)).scalars():
            print(f"{st.id}: {st.full_name}, group_id={st.group_id}")

def update_student(id, name=None, group_id=None):
    with SessionLocal() as s:
        obj = s.get(Student, id)
        if not obj:
            print("Student not found")
            return
        if name:
            obj.full_name = name
        if group_id:
            obj.group_id = group_id
        s.commit()
        print(f"Student updated: {obj.id} {obj.full_name}, group_id={obj.group_id}")

def remove_student(id):
    with SessionLocal() as s:
        obj = s.get(Student, id)
        if not obj:
            print("Student not found")
            return
        s.delete(obj)
        s.commit()
        print(f"Student removed: {id}")


# ==== Subject CRUD ====
def create_subject(name, teacher_id=None):
    with SessionLocal() as s:
        obj = Subject(name=name, teacher_id=teacher_id)
        s.add(obj)
        s.commit()
        print(f"Subject created: {obj.id} {obj.name}, teacher_id={obj.teacher_id}")

def list_subjects():
    with SessionLocal() as s:
        for sub in s.execute(select(Subject)).scalars():
            print(f"{sub.id}: {sub.name}, teacher_id={sub.teacher_id}")

def update_subject(id, name=None, teacher_id=None):
    with SessionLocal() as s:
        obj = s.get(Subject, id)
        if not obj:
            print("Subject not found")
            return
        if name:
            obj.name = name
        if teacher_id:
            obj.teacher_id = teacher_id
        s.commit()
        print(f"Subject updated: {obj.id} {obj.name}, teacher_id={obj.teacher_id}")

def remove_subject(id):
    with SessionLocal() as s:
        obj = s.get(Subject, id)
        if not obj:
            print("Subject not found")
            return
        s.delete(obj)
        s.commit()
        print(f"Subject removed: {id}")


# ==== Grade CRUD ====
def create_grade(student_id, subject_id, grade):
    with SessionLocal() as s:
        obj = Grade(student_id=student_id, subject_id=subject_id, grade=grade)
        s.add(obj)
        s.commit()
        print(f"Grade created: id={obj.id}, student_id={obj.student_id}, subject_id={obj.subject_id}, grade={obj.grade}")

def list_grades():
    with SessionLocal() as s:
        for gr in s.execute(select(Grade)).scalars():
            print(f"{gr.id}: student_id={gr.student_id}, subject_id={gr.subject_id}, grade={gr.grade}, at={gr.graded_at}")

def update_grade(id, grade=None):
    with SessionLocal() as s:
        obj = s.get(Grade, id)
        if not obj:
            print("Grade not found")
            return
        if grade is not None:
            obj.grade = grade
        s.commit()
        print(f"Grade updated: {obj.id} -> {obj.grade}")

def remove_grade(id):
    with SessionLocal() as s:
        obj = s.get(Grade, id)
        if not obj:
            print("Grade not found")
            return
        s.delete(obj)
        s.commit()
        print(f"Grade removed: {id}")


# ==== dispatch table ====
ACTIONS = {
    ("create", "Teacher"): create_teacher,
    ("list", "Teacher"): list_teachers,
    ("update", "Teacher"): update_teacher,
    ("remove", "Teacher"): remove_teacher,

    ("create", "Group"): create_group,
    ("list", "Group"): list_groups,
    ("update", "Group"): update_group,
    ("remove", "Group"): remove_group,

    ("create", "Student"): create_student,
    ("list", "Student"): list_students,
    ("update", "Student"): update_student,
    ("remove", "Student"): remove_student,

    ("create", "Subject"): create_subject,
    ("list", "Subject"): list_subjects,
    ("update", "Subject"): update_subject,
    ("remove", "Subject"): remove_subject,

    ("create", "Grade"): create_grade,
    ("list", "Grade"): list_grades,
    ("update", "Grade"): update_grade,
    ("remove", "Grade"): remove_grade,
}


def main():
    parser = argparse.ArgumentParser(description="CLI for CRUD operations on DB")
    parser.add_argument("-a", "--action", required=True, choices=["create", "list", "update", "remove"])
    parser.add_argument("-m", "--model", required=True, choices=["Teacher", "Group", "Student", "Subject", "Grade"])
    parser.add_argument("-n", "--name", help="Name for create/update")
    parser.add_argument("--id", type=int, help="ID for update/remove")
    parser.add_argument("--group-id", type=int, help="Group ID (for Student)")
    parser.add_argument("--teacher-id", type=int, help="Teacher ID (for Subject)")
    parser.add_argument("--student-id", type=int, help="Student ID (for Grade)")
    parser.add_argument("--subject-id", type=int, help="Subject ID (for Grade)")
    parser.add_argument("--grade", type=int, help="Grade value (for Grade)")
    args = parser.parse_args()

    key = (args.action, args.model)
    func = ACTIONS.get(key)

    if not func:
        print("Action not implemented yet")
        return

    # === dispatching by model/action ===
    if args.model == "Teacher":
        if args.action == "create":
            func(args.name)
        elif args.action == "update":
            func(args.id, args.name)
        else:
            func(args.id) if args.id else func()

    elif args.model == "Group":
        if args.action == "create":
            func(args.name)
        elif args.action == "update":
            func(args.id, args.name)
        else:
            func(args.id) if args.id else func()

    elif args.model == "Student":
        if args.action == "create":
            func(args.name, args.group_id)
        elif args.action == "update":
            func(args.id, args.name, args.group_id)
        else:
            func(args.id) if args.id else func()

    elif args.model == "Subject":
        if args.action == "create":
            func(args.name, args.teacher_id)
        elif args.action == "update":
            func(args.id, args.name, args.teacher_id)
        else:
            func(args.id) if args.id else func()

    elif args.model == "Grade":
        if args.action == "create":
            func(args.student_id, args.subject_id, args.grade)
        elif args.action == "update":
            func(args.id, args.grade)
        else:
            func(args.id) if args.id else func()


if __name__ == "__main__":
    main()
