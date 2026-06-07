import json
import os

# File to store student records
DATA_FILE = "students.json"

def load_students():
    """Load existing student data from file or return empty list."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_student(name, roll_no, cgpa):
    """Save a new student record to the file."""
    students = load_students()

    # Create new student record
    new_student = {
        "name": name,
        "roll_no": roll_no,
        "cgpa": cgpa,
        "record_date": __import__('datetime').datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    students.append(new_student)

    # Save to file
    with open(DATA_FILE, 'w') as f:
        json.dump(students, f, indent=4)

    print(f"\n✅ Student '{name}' added successfully!")
    print(f"📊 Student count: {len(students)}")

def display_students():
    """Display all stored student records."""
    students = load_students()

    if not students:
        print("\n📋 No student records found.")
        return

    print("\n" + "="*60)
    print(f"{'NAME':<30} {'ROLL NO':<15} {'CGPA':<10} {'ADDED'}")
    print("="*60)

    for student in students:
        print(f"{student['name']:<30} {student['roll_no']:<15} {student['cgpa']:<10.2f} {student['record_date']}")

    print("="*60)

def main():
    """Main program to handle student input."""
    print("\n" + "="*60)
    print("           STUDENT RECORD MANAGEMENT SYSTEM")
    print("="*60)

    while True:
        print("\nOptions:")
        print("1. Add new student")
        print("2. View all students")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ")

        if choice == '1':
            print("\n" + "-"*60)
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")

            # Validate CGPA
            while True:
                try:
                    cgpa = float(input("Enter CGPA (0.0 - 10.0): "))
                    if 0.0 <= cgpa <= 10.0:
                        break
                    print("⚠️ CGPA must be between 0.0 and 10.0")
                except ValueError:
                    print("⚠️ Please enter a valid number")

            save_student(name, roll_no, cgpa)

        elif choice == '2':
            display_students()

        elif choice == '3':
            print("\n👋 Thank you for using Student Record Management System!")
            break

        else:
            print("⚠️ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()