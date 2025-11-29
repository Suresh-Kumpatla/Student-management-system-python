import json
import os

DATA_FILE = "students.json"   # JSON file to store student data


# ---------- 1. File Handling Helpers ----------

def load_students():
    """Load students list from JSON file."""
    if not os.path.exists(DATA_FILE):
        return []  # File doesn't exist yet → no students

    with open(DATA_FILE, "r") as f:
        try:
            data = json.load(f)   # JSON → Python object (list)
            return data
        except json.JSONDecodeError:
            # File exists but is empty or corrupted
            return []


def save_students(students):
    """Save students list into JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=4)


# ---------- 2. Core Features ----------

def add_student(students):
    print("\n--- Add Student ---")
    try:
        roll = int(input("Enter roll number: "))
    except ValueError:
        print("Invalid roll number.")
        return

    # Check duplicate roll
    for st in students:
        if st["roll"] == roll:
            print("Student with this roll number already exists.")
            return

    name = input("Enter name: ")
    course = input("Enter course: ")

    try:
        age = int(input("Enter age: "))
    except ValueError:
        print("Invalid age.")
        return

    try:
        marks = float(input("Enter marks: "))
    except ValueError:
        print("Invalid marks.")
        return

    student = {
        "roll": roll,
        "name": name,
        "course": course,
        "age": age,
        "marks": marks
    }

    students.append(student)
    save_students(students)
    print("✔ Student added successfully.")


def view_students(students):
    print("\n--- All Students ---")
    if not students:
        print("No students found.")
        return

    print(f"{'Roll':<6} {'Name':<20} {'Course':<12} {'Age':<5} {'Marks':<6}")
    print("-" * 60)
    for st in students:
        print(f"{st['roll']:<6} {st['name']:<20} {st['course']:<12} {st['age']:<5} {st['marks']:<6}")


def search_student(students):
    print("\n--- Search Student ---")
    try:
        roll = int(input("Enter roll number to search: "))
    except ValueError:
        print("Invalid roll number.")
        return

    for st in students:
        if st["roll"] == roll:
            print("Student found:")
            print(f"Roll   : {st['roll']}")
            print(f"Name   : {st['name']}")
            print(f"Course : {st['course']}")
            print(f"Age    : {st['age']}")
            print(f"Marks  : {st['marks']}")
            return

    print("Student not found.")


def update_student(students):
    print("\n--- Update Student ---")
    try:
        roll = int(input("Enter roll number to update: "))
    except ValueError:
        print("Invalid roll number.")
        return

    for st in students:
        if st["roll"] == roll:
            print("Leave blank if you don't want to change a field.")

            new_name = input(f"Enter new name ({st['name']}): ")
            new_course = input(f"Enter new course ({st['course']}): ")
            new_age = input(f"Enter new age ({st['age']}): ")
            new_marks = input(f"Enter new marks ({st['marks']}): ")

            if new_name.strip():
                st["name"] = new_name
            if new_course.strip():
                st["course"] = new_course
            if new_age.strip():
                try:
                    st["age"] = int(new_age)
                except ValueError:
                    print("Invalid age. Keeping old value.")
            if new_marks.strip():
                try:
                    st["marks"] = float(new_marks)
                except ValueError:
                    print("Invalid marks. Keeping old value.")

            save_students(students)
            print("✔ Student updated successfully.")
            return

    print("Student not found.")


def delete_student(students):
    print("\n--- Delete Student ---")
    try:
        roll = int(input("Enter roll number to delete: "))
    except ValueError:
        print("Invalid roll number.")
        return

    for st in students:
        if st["roll"] == roll:
            students.remove(st)
            save_students(students)
            print("✔ Student deleted successfully.")
            return

    print("Student not found.")


# ---------- 3. Main Menu Loop ----------

def main():
    students = load_students()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
