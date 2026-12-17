
import logging
import os

logging.basicConfig(
    filename="employee.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

USERNAME = os.getenv("APP_USERNAME", "admin")
PASSWORD = os.getenv("APP_PASSWORD", "admin123")

employees = []

def authenticate(username, password):
    if username == USERNAME and password == PASSWORD:
        logging.info("Login successful")
        return True

    logging.warning("Login failed")
    return False

def add_employee(name, task):
    try:
        if not name or not task:
            raise ValueError("Name and task cannot be empty")

        employee = {
            "name": name,
            "task": task,
            "status": "Pending"
        }

        employees.append(employee)
        logging.info("Employee added: %s", name)
        return "Employee added successfully"

    except ValueError as error:
        logging.error(str(error))
        return str(error)

def view_employees():
    return employees
