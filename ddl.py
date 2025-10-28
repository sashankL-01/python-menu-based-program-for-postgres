import psycopg2


def create_students_table(conn):
    sql_command = """
    CREATE TABLE IF NOT EXISTS Students (
        ID SERIAL PRIMARY KEY,
        Name VARCHAR(100) NOT NULL,
        Department VARCHAR(50),
        Age INT
    );
    """

    try:
        with conn.cursor() as cur:
            cur.execute(sql_command)
            conn.commit()
            print("'Students' table created successfully (or already exists).")
    except psycopg2.Error as e:
        print(f"Error creating table: {e}")
        conn.rollback()
