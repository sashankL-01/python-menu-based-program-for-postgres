import psycopg2


def insert_student(conn, name, department, age):
    sql = "INSERT INTO Students (Name, Department, Age) VALUES (%s, %s, %s);"
    try:
        with conn.cursor() as cur:
            cur.execute(sql, (name, department, age))
            conn.commit()
            print(f"Successfully inserted student:{name}")
    except psycopg2.Error as e:
        print(f"Error inserting student:{e}")
        conn.rollback()


def update_student_department(conn, name, new_department):
    sql = "UPDATE Students SET Department = %s WHERE Name = %s;"
    try:
        with conn.cursor() as cur:
            cur.execute(sql, (new_department, name))
            conn.commit()
            if cur.rowcount == 0:
                print(f"No student found with the name: {name}")
            else:
                print(f"Successfully updated department for: {name}")
    except psycopg2.Error as e:
        print(f"Error updating student: {e}")
        conn.rollback()


def delete_student_by_id(conn, student_id):
    sql = "DELETE FROM Students WHERE ID = %s;"
    try:
        with conn.cursor() as cur:
            cur.execute(sql, (student_id,))
            conn.commit()

            if cur.rowcount == 0:
                print(f"No student found with ID: {student_id}")
            else:
                print(f"Successfully deleted student with ID: {student_id}")
    except psycopg2.Error as e:
        print(f"Error deleting student: {e}")
        conn.rollback()
