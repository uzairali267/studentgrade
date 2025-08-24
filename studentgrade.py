# Student Grades Tracker - Interactive Version

students = {}

def add_student():
    name = input("Enter student name: ")
    if name not in students:
        students[name] = {}
        print(f"{name} added successfully!\n")
    else:
        print(f"{name} already exists!\n")

def add_grade():
    name = input("Enter student name: ")
    if name not in students:
        print("Student not found! Please add them first.\n")
        return
    subject = input("Enter subject name: ")
    try:
        grade = float(input("Enter grade (0-100): "))
        students[name][subject] = grade
        print(f"Grade {grade} added for {name} in {subject}!\n")
    except ValueError:
        print("Invalid grade! Please enter a number.\n")

def calculate_average(name):
    if name in students and students[name]:
        grades = students[name].values()
        return sum(grades) / len(grades)
    return 0

def student_average():
    name = input("Enter student name: ")
    if name in students:
        avg = calculate_average(name)
        print(f"{name}'s average grade: {avg:.2f}\n")
    else:
        print("Student not found!\n")

def subject_average():
    subject = input("Enter subject name: ")
    total, count = 0, 0
    for grades in students.values():
        if subject in grades:
            total += grades[subject]
            count += 1
    if count:
        print(f"Average grade in {subject}: {total/count:.2f}\n")
    else:
        print("No grades found for this subject.\n")

def show_all():
    if not students:
        print("No students added yet.\n")
        return
    for name, grades in students.items():
        print(f"\n{name}:")
        for subject, grade in grades.items():
            print(f"  {subject}: {grade}")
        print(f"  Average: {calculate_average(name):.2f}")
    print()

def menu():
    while True:
        print("=== Student Grades Tracker ===")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. Show All Students & Grades")
        print("4. Student Average")
        print("5. Subject Average")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        print()
        
        if choice == "1":
            add_student()
        elif choice == "2":
            add_grade()
        elif choice == "3":
            show_all()
        elif choice == "4":
            student_average()
        elif choice == "5":
            subject_average()
        elif choice == "6":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

# Run program
menu()
