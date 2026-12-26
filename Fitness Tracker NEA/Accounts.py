#Accounts/Users
import sqlite3
import hashlib
import hmac

def create_user(username, password):
    conn = sqlite3.connect("fitness_tracker.db")
    cursor = conn.cursor()

    password_hash = hashlib.sha256(
        password.encode()
    ).hexdigest()

    try:
        cursor.execute("""
            INSERT INTO users (username, password_hash)
            VALUES (? ?)
        """, (username, password_hash))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def login_user(username,password):

    conn = sqlite3.connect("fitness_tracker.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id, password_hash FROM users WHERE username = ?",
        (username,)
        )

    user = cursor.fetchone()
    conn.close()

    if user is None:
        return None

    user_id, stored_hash = user

    password_hash = hashlib.sha256(
        password.encode()
    ).hexdigest()

    if hmac.compare_digest(password_hash, stored_hash):
        return user_id
    else:
        return None