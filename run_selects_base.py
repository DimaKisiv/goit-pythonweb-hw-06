from my_select import (
    select_1, select_2, select_3, select_4, select_5,
    select_6, select_7, select_8, select_9, select_10
)

def run_base_selects():
    print("\n1) Top 5 students by avg grade")
    print(select_1())

    print("\n2) Best student on subject 'Math'")
    print(select_2("Math"))

    print("\n3) Avg grade per group for subject 'Math'")
    print(select_3("Math"))

    print("\n4) Overall avg grade")
    print(select_4())

    print("\n5) Courses taught by given teacher (Johnny Ellis)")
    teacher_name = "Johnny Ellis"
    print(select_5(teacher_name))

    print("\n6) Students in group 'G-101'")
    print(select_6("G-101"))

    print("\n7) Grades in group 'G-101' for subject 'Math'")
    print(select_7("G-101", "Math"))

    print("\n8) Avg grade given by teacher (Johnny Ellis)")
    print(select_8(teacher_name))

    print("\n9) Courses attended by student (Jody Watson)")
    student_name = "Jody Watson"
    print(select_9(student_name))

    print("\n10) Courses of given student (Jody Watson) taught by given teacher (Johnny Ellis)")
    print(select_10(student_name, teacher_name))
