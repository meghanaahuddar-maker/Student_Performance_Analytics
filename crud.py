import sqlite3
import bcrypt
from database import connect

# Calculate Percentage

def calculate_percentage(mathematics, science, social_science, computer, english):
    return round(
        (mathematics + science + social_science + computer + english) / 5,
        2
    )

# Calculate Grade

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

# Add Student

def add_student(
    name,
    age,
    gender,
    mathematics,
    science,
    social_science,
    computer,
    english,
    attendance,
    username,
    password
):

    conn = connect()
    cursor = conn.cursor()
    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    ).decode()
    cursor.execute("""
    INSERT INTO students(
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance,
        username,
        password
    )
    VALUES(?,?,?,?,?,?,?,?,?,?,?)
    """,
    (
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance,
        username,
        hashed_password
    ))

    conn.commit()
    conn.close()
# View Students

def get_students():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT
        id,
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance
    FROM students
    ORDER BY id DESC
    """)
    students = cursor.fetchall()
    conn.close()
    return students

# Get Student By ID

def get_student(student_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT
        id,
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance
    FROM students
    WHERE id=?
    """, (student_id,))
    student = cursor.fetchone()
    conn.close()
    return student

# Update Student

def update_student(
    student_id,
    name,
    age,
    gender,
    mathematics,
    science,
    social_science,
    computer,
    english,
    attendance
):

    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE students
    SET
        name=?,
        age=?,
        gender=?,
        mathematics=?,
        science=?,
        social_science=?,
        computer=?,
        english=?,
        attendance=?
    WHERE id=?
    """,
    (
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance,
        student_id
    ))

    conn.commit()
    conn.close()

# Delete Student

def delete_student(student_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )
    conn.commit()
    conn.close()

# Search Student

def search_students(keyword):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT
        id,
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance
    FROM students
    WHERE name LIKE ?
    ORDER BY id DESC
    """,
    ('%' + keyword + '%',))
    students = cursor.fetchall()
    conn.close()
    return students

# Dashboard Statistics

def get_dashboard_stats():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]
    cursor.execute("""
    SELECT AVG(
        (
            mathematics +
            science +
            social_science +
            computer +
            english
        ) / 5
    )
    FROM students
    """)
    average_percentage = cursor.fetchone()[0]
    if average_percentage is None:
        average_percentage = 0
    cursor.execute("""
    SELECT MAX(
        (
            mathematics +
            science +
            social_science +
            computer +
            english
        ) / 5
    )
    FROM students
    """)
    highest_percentage = cursor.fetchone()[0]
    if highest_percentage is None:
        highest_percentage = 0
    cursor.execute("""
    SELECT AVG(attendance)
    FROM students
    """)
    average_attendance = cursor.fetchone()[0]
    if average_attendance is None:
        average_attendance = 0
    conn.close()
    return {
        "total_students": total_students,
        "average_percentage": round(average_percentage, 2),
        "highest_percentage": round(highest_percentage, 2),
        "average_attendance": round(average_attendance, 2)
    }

# Top Students

def get_top_students(limit=5):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT
        id,
        name,
        (
            mathematics +
            science +
            social_science +
            computer +
            english
        ) / 5 AS percentage
    FROM students
    ORDER BY percentage DESC
    LIMIT ?
    """, (limit,))
    students = cursor.fetchall()
    conn.close()
    return students

import sqlite3
import bcrypt
from database import connect

# Calculate Percentage

def calculate_percentage(mathematics, science, social_science, computer, english):
    return round(
        (mathematics + science + social_science + computer + english) / 5,
        2
    )

# Calculate Grade

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

# Add Student

def add_student(
    name,
    age,
    gender,
    mathematics,
    science,
    social_science,
    computer,
    english,
    attendance,
    username,
    password
):
    conn = connect()
    cursor = conn.cursor()
    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    ).decode()
    cursor.execute("""
    INSERT INTO students(
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance,
        username,
        password
    )
    VALUES(?,?,?,?,?,?,?,?,?,?,?)
    """,
    (
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance,
        username,
        hashed_password
    ))

    conn.commit()
    conn.close()

# View Students

def get_students():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT
        id,
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance
    FROM students
    ORDER BY id DESC
    """)
    students = cursor.fetchall()
    conn.close()
    return students

# Get Student By ID

def get_student(student_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT
        id,
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance
    FROM students
    WHERE id=?
    """, (student_id,))
    student = cursor.fetchone()
    conn.close()
    return student

# Update Student

def update_student(
    student_id,
    name,
    age,
    gender,
    mathematics,
    science,
    social_science,
    computer,
    english,
    attendance
):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE students
    SET
        name=?,
        age=?,
        gender=?,
        mathematics=?,
        science=?,
        social_science=?,
        computer=?,
        english=?,
        attendance=?
    WHERE id=?
    """,
    (
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance,
        student_id
    ))
    conn.commit()
    conn.close()

# Delete Student

def delete_student(student_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )
    conn.commit()
    conn.close()

# Search Student

def search_students(keyword):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT
        id,
        name,
        age,
        gender,
        mathematics,
        science,
        social_science,
        computer,
        english,
        attendance
    FROM students
    WHERE name LIKE ?
    ORDER BY id DESC
    """,
    ('%' + keyword + '%',))
    students = cursor.fetchall()
    conn.close()
    return students

# Dashboard Statistics

def get_dashboard_stats():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]
    cursor.execute("""
    SELECT AVG(
        (
            mathematics +
            science +
            social_science +
            computer +
            english
        ) / 5
    )
    FROM students
    """)
    average_percentage = cursor.fetchone()[0]
    if average_percentage is None:
        average_percentage = 0
    cursor.execute("""
    SELECT MAX(
        (
            mathematics +
            science +
            social_science +
            computer +
            english
        ) / 5
    )
    FROM students
    """)
    highest_percentage = cursor.fetchone()[0]
    if highest_percentage is None:
        highest_percentage = 0
    cursor.execute("""
    SELECT AVG(attendance)
    FROM students
    """)
    average_attendance = cursor.fetchone()[0]
    if average_attendance is None:
        average_attendance = 0
    conn.close()
    return {
        "total_students": total_students,
        "average_percentage": round(average_percentage, 2),
        "highest_percentage": round(highest_percentage, 2),
        "average_attendance": round(average_attendance, 2)
    }

# Top Students

def get_top_students(limit=5):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT
        id,
        name,
        (
            mathematics +
            science +
            social_science +
            computer +
            english
        ) / 5 AS percentage
    FROM students
    ORDER BY percentage DESC
    LIMIT ?
    """, (limit,))
    students = cursor.fetchall()
    conn.close()
    return students

def get_student_by_username(username):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT *
    FROM students
    WHERE username = ?
    """, (username,))
    student = cursor.fetchone()
    conn.close()
    return student