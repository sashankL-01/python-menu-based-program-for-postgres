# db_connector.py
import psycopg2
from psycopg2 import OperationalError


def connect_to_db():
    conn = None
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="studentdb",
            user="postgres",
            password="admin123",
            port="5432",
        )
        print("Database connection successful.")
    except OperationalError as e:
        print(f"The error '{e}' occurred")
        print("Please ensure PostgreSQL is running in Docker and 'studentdb' exists.")
        conn = None
    return conn


def close_connection(conn):
    """Closes the database connection gracefully."""
    if conn is not None:
        conn.close()
        print("Database connection closed.")
