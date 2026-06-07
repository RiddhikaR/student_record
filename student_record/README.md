# Student Record Management System

A simple Python program to record and manage student information.

## Features

- Add new student records with name, roll number, and CGPA
- View all stored student records
- Automatic timestamping
- Data stored in JSON format

## Setup

No external packages required. Just Python 3.x

## Usage

1. Run the script:
   ```bash
   python main.py
   ```

2. Follow the prompts:
   - Enter `1` to add a new student
   - Enter `2` to view all students
   - Enter `3` to exit

## Storage

Student records are stored in `students.json` file in the same directory as the script.

## Data Structure

Each student record includes:
- `name`: Student's name
- `roll_no`: Student's roll number
- `cgpa`: Student's CGPA (0.0 - 10.0)
- `record_date`: When the record was added

## Example Output

```
============================================================
           STUDENT RECORD MANAGEMENT SYSTEM
============================================================

Options:
1. Add new student
2. View all students
3. Exit

Enter your choice (1-3): 1

------------------------------------------------------------
Enter student name: John Doe
Enter roll number: CS001
Enter CGPA (0.0 - 10.0): 8.5

✅ Student 'John Doe' added successfully!
📊 Student count: 1

Options:
1. Add new student
2. View all students
3. Exit
```