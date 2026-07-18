import sqlite3

def create_table():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        study_hours REAL,
        attendance REAL,
        previous_marks REAL,
        assignments REAL,
        predicted_marks REAL
    )
    """)

    conn.commit()
    conn.close()

def save_prediction(
    study_hours,
    attendance,
    previous_marks,
    assignments,
    predicted_marks
):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO predictions
    (
        study_hours,
        attendance,
        previous_marks,
        assignments,
        predicted_marks
    )
    VALUES (?, ?, ?, ?, ?)
    """, (
        study_hours,
        attendance,
        previous_marks,
        assignments,
        predicted_marks
    ))

    conn.commit()
    conn.close()