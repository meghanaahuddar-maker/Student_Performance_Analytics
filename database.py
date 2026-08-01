import sqlite3

DATABASE = "students.db"


def connect():
    return sqlite3.connect(DATABASE)


def create_tables():

    conn = connect()
    cursor = conn.cursor()

    # Students table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    mathematics REAL,
    science REAL,
    social_science REAL,
    computer REAL,
    english REAL,
    attendance REAL,
    username TEXT UNIQUE,
    password TEXT
    )
    """)

    # Admin table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS admin (
        username TEXT PRIMARY KEY,
        password TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_tables()
    print("✅ Database initialized successfully.")