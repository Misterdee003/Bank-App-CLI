def calculate_grade(score):
    if score >= 70:
        return "A", "Excellent"
    elif score >= 60:
        return "B", "Very Good"
    elif score >= 50:
        return "C", "Good"
    elif score >= 45:
        return "D", "Pass"
    else:
        return "F, Fail"

students = []
try:
    number_of_students = int(input("Enter number of students: "))
    for i in range(number_of_students):
        print(f"\nStudent {i +1}")
        name = input("Enter your name: ")
        score = int(input("Enter Score: "))
        grade, remark = calculate_grade(score)

        student = {
            "name": name,
            "score": score,
            "grade": grade,
            "remark": remark
             }
        students.append(student)

    print("\n ========= Students Grade ===============")
    for student in students:
        print(f"Name: {student['name']}")
        print(f"Score: {student['score']}")
        print(f"Grade: {student['grade']}")
        print(f"Remark: {student['remark']}")
except ValueError:
    print("Invalid number, please enter a valid number")
