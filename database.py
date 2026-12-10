import sqlite3

def connect_db():
    conn = sqlite3.connect("students.db")
    return conn
def create_table():
    conn = connect_db()
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        course TEXT,
        marks INTEGER NOT NULL
    )
""")
    conn.commit()
    conn.close()

def add_student(name,age,course,marks):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name,age,course,marks) VALUES (?,?,?,?)", (name, age, course, marks))
    conn.commit()
    conn.close()
    print("Student added successfully")

def view_students():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    for student in students:
        print(student)
    conn.close()

def search_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
    student = cursor.fetchone()
    if student:
        print(student)
    else:
        print("Student not found")
    conn.close()

def update_student(student_id, marks):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE STUDENTS
        SET MARKS = ?
        WHERE ID= ?
        """ ,  (marks, student_id))
    conn.commit()
    if cursor.rowcount>0:
        print("Student marks updated successfully")
    else:
        print("Student not found")
    conn.close()

def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?" , (student_id,))
    conn.commit()
    if cursor.rowcount > 0:
        print("Student deleted successfully")
    else:
        print("Student not found") 
    conn.close()

if __name__ == "__main__":
    create_table()
    print("Database and table created successfully!")
    
