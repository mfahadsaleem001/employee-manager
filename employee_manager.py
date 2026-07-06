from employee import Employee
from database import Database


class EmployeeManager:
    def __init__(self):
        self.database = Database()

    def add_employee(
        self,
        full_name,
        email,
        department,
        position,
        salary,
        joining_date
    ):
        employee = Employee(
            full_name=full_name,
            email=email,
            department=department,
            position=position,
            salary=float(salary),
            joining_date=joining_date
        )

        self.database.add_employee(employee)

    def view_employees(self):
        return self.database.get_all_employees()

    def search_employee(self, keyword):
        return self.database.search_employee(keyword)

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
        self.database.update_employee(
            employee_id,
            full_name,
            email,
            department,
            position,
            salary,
            joining_date
        )

    def delete_employee(self, employee_id):
        self.database.delete_employee(employee_id)