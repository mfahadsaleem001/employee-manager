from employee_manager import EmployeeManager
from tabulate import tabulate

manager = EmployeeManager()


while True:
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        full_name = input("Full Name: ")
        email = input("Email: ")
        department = input("Department: ")
        position = input("Position: ")
        salary = input("Salary: ")
        joining_date = input("Joining Date (YYYY-MM-DD): ")

        try:
            manager.add_employee(
                full_name,
                email,
                department,
                position,
                salary,
                joining_date
            )
            print("\nEmployee added successfully.")
        except Exception as error:
            print(f"\nError: {error}")

    elif choice == "2":
        employees = manager.view_employees()

        if not employees:
            print("\nNo employees found.")
        else:
            headers = [
                "ID",
                "Full Name",
                "Email",
                "Department",
                "Position",
                "Salary",
                "Joining Date"
            ]

            print()
            print(tabulate(employees, headers=headers, tablefmt="grid"))

    elif choice == "3":
        keyword = input("Enter Name or Email: ")

        employees = manager.search_employee(keyword)

        if not employees:
            print("\nEmployee not found.")
        else:
            headers = [
                "ID",
                "Full Name",
                "Email",
                "Department",
                "Position",
                "Salary",
                "Joining Date"
            ]
            
            print()
            print(tabulate(employees, headers=headers, tablefmt="grid"))

    elif choice == "4":
        employee_id = int(input("Employee ID: "))
        full_name = input("Full Name: ")
        email = input("Email: ")
        department = input("Department: ")
        position = input("Position: ")
        salary = input("Salary: ")
        joining_date = input("Joining Date (YYYY-MM-DD): ")

        try:
            manager.update_employee(
                employee_id,
                full_name,
                email,
                department,
                position,
                salary,
                joining_date
            )
            print("\nEmployee updated successfully.")
        except Exception as error:
            print(f"\nError: {error}")

    elif choice == "5":
        employee_id = int(input("Employee ID: "))
        confirm = input("Are you sure? (y/n): ")

        if confirm.lower() == "y":
            try:
                manager.delete_employee(employee_id)
                print("\nEmployee deleted successfully.")
            except Exception as error:
                print(f"\nError: {error}")

    elif choice == "6":
        print("\nGoodbye!")
        break

    else:
        print("\nInvalid choice.")