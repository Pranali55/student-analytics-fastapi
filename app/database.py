import sqlite3

def save_prediction(data, result):
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            attendance INTEGER,
            study_hours INTEGER,
            previous_score INTEGER,
            result INTEGER
        )
    """)

    cur.execute("""
        INSERT INTO predictions (attendance, study_hours, previous_score, result)
        VALUES (?, ?, ?, ?)
    """, (
        data.attendance,
        data.study_hours,
        data.previous_score,
        result
    ))

    conn.commit()
    conn.close()
