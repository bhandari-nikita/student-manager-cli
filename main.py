import json
import os

FILE_NAME = "data.json"

#Load data
def load_data():
    if not os.path.exists(FILE_NAME):
        return {}

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return {}
    
#Save data
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

#Add student
def add_student(data):
    name = input("Enter student name:")

    if name in data:
        print("Student already exists.")
        return
    
    try:
        marks = float(input("Enter student marks (0-100):"))
        if marks < 0 or marks > 100:
            print("Invalid marks.")
            return
    except ValueError:
        print("Invalid input.")
        return
    
    data[name] = marks
    save_data(data)
    print(f"{name} successfully added with marks {marks}.")

#View students
def view_students(data):
    if not data:
        print("No students found.")
    else:
        print("\nStudent List:")
        for name, marks in sorted(data.items()):
            print(f"{name:<10}: {marks}")

#Grade logic
def get_grade(marks):
    if marks >= 90: return "A"
    elif marks >= 75: return "B"
    elif marks >= 60: return "C"
    elif marks >= 40: return "D"
    else: return "F"

#Check results
def check_result(data):
    name = input("Enter name: ")

    if name not in data:
        print("Student not found.")
        return
    
    marks = data[name]
    grade = get_grade(marks)

    print(f"Marks: {marks}")
    print(f"Grade: {grade}")
    print("PASS" if marks >= 40 else "FAIL")

#Update student
def update_student(data):
    name = input("Enter student name to update: ")

    if name not in data:
        print("Student not found.")
        return
    
    try:
        new_marks = float(input("Enter new marks: "))
        if new_marks < 0 or new_marks > 100:
            print("Invalid marks.")
            return
        data[name] = new_marks
        save_data(data)
        print("Updated successfully.")
    except ValueError:
        print("Invalid input.")

# Delete student
def delete_student(data):
    name = input("Enter student name to delete: ")

    if name in data:
        del data[name]
        save_data(data)
        print("Deleted successfully.")
    else:
        print("Student not found.")

# Show average marks
def show_average(data):
    if not data:
        print("No data available.")
        return

    avg = sum(data.values()) / len(data)
    print(f"Average Marks: {avg:.2f}")

# Show topper students
def show_top_students(data):
    if not data:
        print("No data available.")
        return

    sorted_students = sorted(data.items(), key=lambda x: x[1], reverse=True)

    print("\nTop Students:")
    for i, (name, marks) in enumerate(sorted_students[:3], start=1):
        print(f"{i}. {name} - {marks}")

# Main loop
def main():
    data = load_data()

    while True:
        print("\n========================")
        print("  STUDENT MANAGER CLI")
        print("========================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Check Result")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Show Average Marks")
        print("7. Show Top 3 Students")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student(data)
        elif choice == "2":
            view_students(data)
        elif choice == "3":
            check_result(data)
        elif choice == "4":
            update_student(data)
        elif choice == "5":
            delete_student(data)
        elif choice == "6":
            show_average(data)
        elif choice == "7":
            show_top_students(data)
        elif choice == "8":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()