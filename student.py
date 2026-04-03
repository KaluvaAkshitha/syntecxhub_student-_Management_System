import json

# ---------------- Student Class ----------------
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


# ---------------- Manager Class ----------------
class StudentManager:
    def __init__(self):
        self.students = []
        self.load_students()

    # Load data from JSON
    def load_students(self):
        try:
            with open("students.json", "r") as file:
                data = json.load(file)
                for s in data:
                    self.students.append(Student(s["student_id"], s["name"], s["grade"]))
        except:
            self.students = []

    # Save data
    def save_students(self):
        with open("students.json", "w") as file:
            json.dump([s.to_dict() for s in self.students], file, indent=4)

    # Add student
    def add_student(self):
        sid = input("Enter Student ID: ")
        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        for s in self.students:
            if s.student_id == sid:
                print("Student ID already exists!")
                return

        student = Student(sid, name, grade)
        self.students.append(student)
        self.save_students()

        print("Student added successfully!")

    # View students
    def view_students(self):
        if not self.students:
            print("No students found.")
        else:
            print("\nStudent List:")
            for s in self.students:
                print(f"ID: {s.student_id} | Name: {s.name} | Grade: {s.grade}")

    # Update student
    def update_student(self):
        sid = input("Enter Student ID to update: ")

        for s in self.students:
            if s.student_id == sid:
                s.name = input("Enter new name: ")
                s.grade = input("Enter new grade: ")
                self.save_students()
                print("Student updated successfully!")
                return

        print("Student not found!")

    # Delete student
    def delete_student(self):
        sid = input("Enter Student ID to delete: ")

        for s in self.students:
            if s.student_id == sid:
                self.students.remove(s)
                self.save_students()
                print("Student deleted successfully!")
                return

        print("Student not found!")

    # Search student
    def search_student(self):
        keyword = input("Enter Student ID or Name: ")

        for s in self.students:
            if s.student_id == keyword or s.name.lower() == keyword.lower():
                print(f"ID: {s.student_id} | Name: {s.name} | Grade: {s.grade}")
                return

        print("Student not found!")

    # Sort students
    def sort_students(self):
        sorted_students = sorted(self.students, key=lambda x: x.name)

        print("\nSorted Student List:")
        for s in sorted_students:
            print(f"ID: {s.student_id} | Name: {s.name} | Grade: {s.grade}")

    # Total students
    def total_students(self):
        print("Total Students:", len(self.students))

    # Grade report
    def grade_report(self):
        report = {}

        for s in self.students:
            report[s.grade] = report.get(s.grade, 0) + 1

        print("\nGrade Report:")
        for grade, count in report.items():
            print(f"{grade}: {count} students")

    # Export report
    def export_report(self):
        with open("student_report.txt", "w") as file:
            for s in self.students:
                file.write(f"{s.student_id}, {s.name}, {s.grade}\n")

        print("Report exported successfully!")


# ---------------- Main Program ----------------
manager = StudentManager()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Sort Students")
    print("7. Total Students")
    print("8. Grade Report")
    print("9. Export Report")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        manager.add_student()

    elif choice == "2":
        manager.view_students()

    elif choice == "3":
        manager.update_student()

    elif choice == "4":
        manager.delete_student()

    elif choice == "5":
        manager.search_student()

    elif choice == "6":
        manager.sort_students()

    elif choice == "7":
        manager.total_students()

    elif choice == "8":
        manager.grade_report()

    elif choice == "9":
        manager.export_report()

    elif choice == "10":
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
