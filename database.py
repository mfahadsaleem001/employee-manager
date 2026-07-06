import sqlite3


class Database:
    def __init__(self, db_name="employees.db"):
        self.db_name = db_name
        self.create_table()

    def connect(self):
        return sqlite3.connect(self.db_name)

    def create_table(self):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    department TEXT NOT NULL,
                    position TEXT NOT NULL,
                    salary REAL NOT NULL,
                    joining_date TEXT NOT NULL
                )
            """)
            connection.commit()

    def add_employee(self, employee):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO employees (
                    full_name,
                    email,
                    department,
                    position,
                    salary,
                    joining_date
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                employee.full_name,
                employee.email,
                employee.department,
                employee.position,
                employee.salary,
                employee.joining_date
            ))
            connection.commit()

    def get_all_employees(self):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM employees")
            return cursor.fetchall()

    def search_employee(self, keyword):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT *
                FROM employees
                WHERE full_name LIKE ?
                OR email LIKE ?
            """, (f"%{keyword}%", f"%{keyword}%"))
            return cursor.fetchall()

    def update_employee(
        self,
        employee_id,
        full_name,
        email,
        department,
        position,
        salary,
        joining_date
    ):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("""
                UPDATE employees
                SET
                    full_name = ?,
                    email = ?,
                    department = ?,
                    position = ?,
                    salary = ?,
                    joining_date = ?
                WHERE id = ?
            """, (
                full_name,
                email,
                department,
                position,
                salary,
                joining_date,
                employee_id
            ))
            connection.commit()

    def delete_employee(self, employee_id):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "DELETE FROM employees WHERE id = ?",
                (employee_id,)
            )
            connection.commit()