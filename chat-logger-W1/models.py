from datetime import datetime
import sqlite3

def save_message(text):
    conn = sqlite3.connect("chat_logs.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO messages (text, timestamp) VALUES (?, ?)",
        (text, datetime.now().isoformat(timespec="seconds"))
    )

    conn.commit()
    conn.close()

def get_messages():
    conn = sqlite3.connect("chat_logs.db")
    cursor = conn.cursor()

    cursor.execute("SELECT text, timestamp FROM messages")
    rows = cursor.fetchall()

    conn.close()
    return rows

def clear_messages():
    conn = sqlite3.connect("chat_logs.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM messages")

    conn.commit()
    conn.close()

