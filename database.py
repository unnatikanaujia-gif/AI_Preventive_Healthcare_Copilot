import sqlite3
from datetime import datetime

DB_PATH = "database/patient_history.db"

conn = sqlite3.connect(DB_PATH, check_same_thread=False)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fullname TEXT,
    email TEXT UNIQUE,
    age INTEGER,
    gender TEXT,
    password TEXT,
    created_at TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    date TEXT,
    diabetes TEXT,
    heart TEXT,
    kidney TEXT,
    hypertension TEXT,
    overall_score INTEGER,
    doctor_summary TEXT
)
""")

conn.commit()


def create_user(fullname, email, age, gender, password):
    try:
        cursor.execute("""
        INSERT INTO users(fullname,email,age,gender,password,created_at)
        VALUES(?,?,?,?,?,?)
        """,
        (
            fullname,
            email,
            age,
            gender,
            password,
            datetime.now().strftime("%d-%m-%Y %H:%M")
        ))
        conn.commit()
        return True
    except:
        return False


def authenticate(email, password):

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )

    return cursor.fetchone()


def save_history(
    patient_name,
    diabetes,
    heart,
    kidney,
    hypertension,
    score,
    summary
):

    cursor.execute("""
    INSERT INTO history
    (
        patient_name,
        date,
        diabetes,
        heart,
        kidney,
        hypertension,
        overall_score,
        doctor_summary
    )

    VALUES(?,?,?,?,?,?,?,?)
    """,

    (

        patient_name,

        datetime.now().strftime("%d-%m-%Y %H:%M"),

        diabetes,
        heart,
        kidney,
        hypertension,

        score,

        summary

    ))

    conn.commit()

   


def get_history():

    cursor.execute(
        "SELECT * FROM history ORDER BY id DESC"
    )

    return cursor.fetchall()
   