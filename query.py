import psycopg2


def print_results(results, description="Query Results"):
    if not results:
        print(f"No results found for '{description}'.")
        return

    print(f"\n--- {description} ---")
    for row in results:
        print(row)
    print("------------------------\n")


def get_all_students(conn):
    sql = "SELECT ID, Name, Department, Age FROM Students;"
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
            results = cur.fetchall()
            print_results(results, "All Students")
    except psycopg2.Error as e:
        print(f"Error querying all students: {e}")


def get_students_by_department(conn, department):
    sql = "SELECT ID, Name, Department, Age FROM Students WHERE Department = %s;"
    try:
        with conn.cursor() as cur:
            cur.execute(sql, (department,))
            results = cur.fetchall()
            print_results(results, f"Students in {department}")
    except psycopg2.Error as e:
        print(f"Error querying by department: {e}")


def get_avg_age_by_department(conn):
    sql = """
    SELECT Department, AVG(Age) as AverageAge
    FROM Students
    GROUP BY Department;
    """
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
            results = cur.fetchall()
            print_results(results, "Average Age by Department")
    except psycopg2.Error as e:
        print(f"Error querying average age: {e}")


def get_students_by_name_pattern(conn, letter):
    sql = "SELECT ID, Name, Department, Age FROM Students WHERE Name LIKE %s;"
    pattern = f"{letter}%"
    try:
        with conn.cursor() as cur:
            cur.execute(sql, (pattern,))
            results = cur.fetchall()
            print_results(results, f"Students whose name starts with '{letter}'")
    except psycopg2.Error as e:
        print(f"Error querying by name pattern: {e}")
