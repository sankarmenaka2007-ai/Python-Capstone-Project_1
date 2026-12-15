import sqlite3
from contextlib import contextmanager
import os

def get_connection(database_path):
    os.makedirs(os.path.dirname(database_path) or ".", exist_ok=True)
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection

@contextmanager
def database_connection(database_path):
    connection = get_connection(database_path)
    try:
        yield connection
        connection.commit()
    except sqlite3.Error:
        connection.rollback()
        raise
    finally:
        connection.close()

def init_db(database_path):
    with database_connection(database_path) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL
            )
        """)
