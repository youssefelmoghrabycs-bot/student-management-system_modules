def student_list():
    if len(names) == 0:
        print("No students found")
        return

    print("\nStudents Data:\n")

    for i in range(len(names)):
        print(
            f"Name: {names[i]} | "
            f"Age: {ages[i]} | "
            f"Grade: {grads[i]} | "
            f"Department: {department[i]}"
        )
