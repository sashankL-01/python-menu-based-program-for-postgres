import connection
import ddl as ddl
import dml as dml
import query as query


def get_student_details():
    try:
        name = input("Enter student name: ")
        department = input("Enter department: ")
        age = int(input("Enter age: "))
        if not name or not department:
            print("Name and department cannot be empty.")
            return None
        return name, department, age
    except ValueError:
        print("Invalid input for age. Please enter a number.")
        return None


def get_id_for_delete():
    try:
        student_id = int(input("Enter student ID to delete: "))
        return student_id
    except ValueError:
        print("Invalid input. Please enter a numerical ID.")
        return None


def show_query_menu(conn):
    while True:
        print("\n--- Query Menu ---")
        print("1. Show All Students")
        print("2. Find Students by Department")
        print("3. Show Average Age by Department")
        print("4. Find Students by Name (Pattern)")
        print("5. Back to Main Menu")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            query.get_all_students(conn)
        elif choice == "2":
            dept = input("Enter department name: ")
            query.get_students_by_department(conn, dept)
        elif choice == "3":
            query.get_avg_age_by_department(conn)
        elif choice == "4":
            letter = input("Enter the first letter of the name: ")
            if letter:
                query.get_students_by_name_pattern(conn, letter[0])
            else:
                print("Please enter a letter.")
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


def main_menu():
    conn = connection.connect_to_db()
    if conn is None:
        return

    try:
        while True:
            print("\n--- Main Menu ---")
            print("1. Create 'Students' Table")
            print("2. Insert New Student")
            print("3. Update Student Department")
            print("4. Delete Student by ID")
            print("5. Query Data")
            print("6. Exit")

            choice = input("Enter your choice (1-6): ")

            if choice == "1":
                ddl.create_students_table(conn)

            elif choice == "2":
                details = get_student_details()
                if details:
                    name, dept, age = details
                    dml.insert_student(conn, name, dept, age)

            elif choice == "3":
                name = input("Enter student name to update: ")
                new_dept = input("Enter new department: ")
                dml.update_student_department(conn, name, new_dept)

            elif choice == "4":
                student_id = get_id_for_delete()
                if student_id is not None:
                    dml.delete_student_by_id(conn, student_id)

            elif choice == "5":
                show_query_menu(conn)

            elif choice == "6":
                print("Exiting program.")
                break

            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        connection.close_connection(conn)


if __name__ == "__main__":
    main_menu()
