import bcrypt
from database import connect

#create default admin
def create_default_admin():
    conn = connect()
    cursor = conn.cursor()
    username = "admin"
    password = "admin123"
    cursor.execute(
        "SELECT * FROM admin WHERE username=?",
        (username,)
    )
    admin = cursor.fetchone()
    if admin is None:
        hashed_password = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        ).decode()
        cursor.execute(
            """
            INSERT INTO admin(username, password)
            VALUES(?,?)
            """,
            (username, hashed_password)
        )
        conn.commit()
        print("✅ Default Admin Created")
    else:
        print("✅ Admin Already Exists")
    conn.close()

#login
def login(username, password):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT password FROM admin WHERE username=?",
        (username,)
    )
    row = cursor.fetchone()
    conn.close()
    if row is None:
        return False
    stored_password = row[0]
    return bcrypt.checkpw(
        password.encode(),
        stored_password.encode()
    )

#change password
def change_password(username, new_password):
    conn = connect()
    cursor = conn.cursor()
    hashed_password = bcrypt.hashpw(
        new_password.encode(),
        bcrypt.gensalt()
    ).decode()
    cursor.execute(
        """
        UPDATE admin
        SET password=?
        WHERE username=?
        """,
        (hashed_password, username)
    )
    conn.commit()
    conn.close()

#verify user exist
def user_exists(username):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM admin WHERE username=?",
        (username,)
    )
    exists = cursor.fetchone() is not None
    conn.close()
    return exists

# Student Login
def student_login(username, password):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM students WHERE username=?",
        (username,)
    )

    row = cursor.fetchone()

    conn.close()

    if row is None:
        return False

    stored_password = row[0]

    return bcrypt.checkpw(
        password.encode(),
        stored_password.encode()
    )

# Initialize
if __name__ == "__main__":
    create_default_admin()