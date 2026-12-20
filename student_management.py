import sqlite3

ADD_STUDENT_CANCEL_MESSAGE = "This addition was cancelled."
SEARCH_STUDENT_MESSAGE = "Search cancelled."
UPDATE_STUDENT_MESSAGE = "Update cancelled."
DELETE_STUDENT_MESSAGE = "Deletion cancelled."

def initialize_database():
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Students (
            StudentID INTEGER PRIMARY KEY,
            Name TEXT,
            Course TEXT,
            Score INTEGER
        )
    """)

    connection.commit()
    connection.close()

# connection = sqlite3.connect("students.db")
# cursor = connection.cursor()

# minimum_score = 85
# new_student = (104, "David", "Physics", 76)
# new_score = 90
# student_id = 104
# course = "Biology"

# cursor.execute(
#     "INSERT INTO Students (StudentID, Name, Course, Score) VALUES (?, ?, ?, ?)",
#     new_student
# )
# connection.commit()

# cursor.execute(
#     "UPDATE STUDENTS SET Score = ? WHERE StudentID = ?",
#     (new_score, student_id)
# )
# connection.commit()

# cursor.execute(
#     "DELETE FROM Students WHERE StudentID = ?",
#     (student_id,)
# )
# connection.commit()
# print(cursor.rowcount) # this tells how many database rows were affected by the most recently executed operation.
# if cursor.rowcount > 0:
#     print("Student deleted successfully!")
# else:
#     print("Student not found.")
# cursor.execute(
#     "SELECT * FROM STUDENTS"
# )

# results = cursor.fetchall()
# print(results)
# connection.close()



def validate_score(score):
    return 0 <= score <= 100

def get_score():
    try:
        score = int(input("Enter a score: "))
        is_valid = validate_score(score)
        if not is_valid:
            print("Score must be between 0 and 100.")
            return None
        return score
    except ValueError:
        print("Please enter a valid number.")
        return None 

def get_student_name():
    name = input("Enter name: ")
    name = name.strip()
    if not name:
        print("Student name cannot be empty.")
        return None
    return name

def get_course():
    course = input("Enter course: ")
    course = course.strip()
    if not course:
        print("Course name cannot be empty.")
        return None
    return course


def get_student_id():
    try:
        student_id = int(input("Enter Student ID: "))
        if student_id <= 0:
            print('Student ID must be greater than 0.')
            return None
        return student_id
    except ValueError:
        print("Please enter a valid Student ID.")
        return None



def add_student(student_id, name, course, score):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    if not validate_score(score):
        print("Invalid score. Enter a score between 0 and 100.")
    else:
        try:
            cursor.execute(
                "INSERT INTO Students VALUES (?, ?, ?, ?)",
                (student_id, name, course, score)
            )
            connection.commit()
            result = cursor.rowcount
            if result > 0:
                print("Student added successfully!")
            else:
                print("No row was added")
        except sqlite3.IntegrityError:
            print("Student ID already exists!")
    connection.close()

def delete_student(student_id):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    try:
        cursor.execute("DELETE FROM Students WHERE StudentID = ?", (student_id,))
        deleted_count = cursor.rowcount
        connection.commit()
        if deleted_count > 0:
            print("Student deleted successfully!")
        else:
            print("Student not found.")
    finally:
        connection.close()

def update_student_score(student_id, new_score):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    try:
        cursor.execute(
            "UPDATE Students SET Score = ? WHERE StudentID = ?",
            (new_score, student_id)
        )
        updated_count = cursor.rowcount
        connection.commit()
        if updated_count > 0:
            print("Student score updated successfully!")
        else:
            print("Student not found.")
    finally: 
        connection.close()


def view_all_students():
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Students")
    results = cursor.fetchall()
    if results:
        for result in results:
            (StudentID, Name, Course, Score) = result
            print(f"StudentID: {StudentID} | Name: {Name} | Course: {Course} | Score: {Score}")
    else: 
        print("No students found.")
    connection.close()

def search_student(student_id):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    try:
        cursor.execute(
            "SELECT * FROM Students WHERE StudentID = ?",
            (student_id,)
        )
        result = cursor.fetchone()
        if result:
            (StudentID, Name, Course, Score) = result
            print(f"StudentID: {StudentID} | Name: {Name} | Course: {Course} | Score: {Score}")
        else: 
            print("Student not found.")
    finally:
        connection.close()

# Project: Student Management System
def display_menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print('1. Add Student')
    print('2. View All Students')
    print('3. Search for Student')
    print('4. Update Student Score')
    print('5. Delete Student')
    print('6. Exit')

def get_user_choice():
    choice = input('Enter an option for the menu above: ')
    return choice

def validate_choice(choice):
    return choice in ("1", "2", "3", "4", "5", "6")


def run_menu():
    choice = ""
    while choice != "6":
        display_menu()
        choice = get_user_choice()
        valid_choice = validate_choice(choice)
        while not valid_choice:
            print("Invalid choice. Please try again.")
            choice = get_user_choice()
            valid_choice = validate_choice(choice)
        # print("Valid menu choice!")
        if choice == "1":
            student_id = get_student_id()
            if student_id is None:
                print(ADD_STUDENT_CANCEL_MESSAGE)
            else:
                name = get_student_name()
                if name is None:
                    print(ADD_STUDENT_CANCEL_MESSAGE)
                else:
                    course = get_course()
                    if course is None:
                        print(ADD_STUDENT_CANCEL_MESSAGE)
                    else:
                        score = get_score()
                        if score is None:
                            print(ADD_STUDENT_CANCEL_MESSAGE)
                        else:
                            add_student(student_id, name, course, score)
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            student_id = get_student_id()
            if student_id is None:
                print(SEARCH_STUDENT_MESSAGE)
            else:       
                search_student(student_id)
        elif choice == "4":
            student_id = get_student_id()
            if student_id is None:
                print(UPDATE_STUDENT_MESSAGE)
            else:
                new_score = get_score()
                if new_score is None:
                    print(UPDATE_STUDENT_MESSAGE)
                else:
                    update_student_score(student_id, new_score)
        elif choice == "5":
            student_id = get_student_id()
            if student_id is None:
                print(DELETE_STUDENT_MESSAGE)
            else:
                delete_student(student_id)
        elif choice == "6":
            print("Exiting Student Management System...")
initialize_database()
run_menu()
