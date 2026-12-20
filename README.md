# Python Student Management System

A command-line Student Management System built with Python and SQLite.

## Project Description

This project allows users to manage student records through an interactive command-line menu. It uses SQLite to store student information locally.

## Features

- Add new student records.
- View all registered students.
- Search for a student using their Student ID.
- Update a student's score.
- Delete student records.
- Validate student inputs.
- Automatically create the database and Students table if they do not already exist.

## Technologies Used

- Python
- SQLite
- Git and GitHub

## Database Structure

The Students table contains the following columns:

| Column | Data Type | Description |
|---|---|---|
| StudentID | INTEGER PRIMARY KEY | Unique student identifier |
| Name | TEXT | Student's name |
| Course | TEXT | Student's course |
| Score | INTEGER | Student's score |

## How to Run the Project

1. Make sure Python is installed on your computer.
2. Clone this repository:

   ```bash
   git clone https://github.com/coded-teejay/Python-Student-Management-System.git
   ```

3. Navigate into the project directory:

   ```bash
   cd Python-Student-Management-System
   ```

4. Run the program:

   ```bash
   python student_management.py
   ```

5. The program automatically creates the SQLite database and Students table when necessary.

No additional Python packages are required because SQLite support is included in Python's standard library.

## Important Note

The `students.db` database file is excluded from this repository using `.gitignore`.

When the program is run for the first time, it creates a new database with an empty Students table.

## Author

coded-teejay