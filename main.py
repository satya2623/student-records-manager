import sqlite3
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    course TEXT,
    marks INTEGER
)
""")
conn.commit()

def add_student():
    name = input("Name: ")
    course = input("Course: ")
    marks = int(input("Marks: "))
    cursor.execute("INSERT INTO students (name, course, marks) VALUES (?, ?, ?)",
                   (name, course, marks))
    conn.commit()
    print("Student added!")

def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    if not rows:
        print("No students found")
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Course: {row[2]} | Marks: {row[3]}")

def search_student():
    name = input("Enter name to search: ")
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()
    if not rows:
        print("Not found")
    for row in rows:
        print(row)

def update_marks():
    student_id = int(input("Student ID: "))
    new_marks = int(input("New marks: "))
    cursor.execute("UPDATE students SET marks = ? WHERE id = ?", (new_marks, student_id))
    conn.commit()
    print("Marks updated!")

def delete_student():
    student_id = int(input("Student ID: "))
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    print("Student deleted!")

def top_scorer():
    cursor.execute("SELECT name, marks FROM students ORDER BY marks DESC LIMIT 1")
    row = cursor.fetchone()
    if row:
        print(f"Top scorer: {row[0]} with {row[1]} marks")
    else:
        print("No data")

while True:
    print("\n--- Student Records Manager ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Top Scorer")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_marks()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        top_scorer()
    elif choice == "7":
        print("Bye!")
        break
    else:
        print("Invalid choice")

conn.close()
