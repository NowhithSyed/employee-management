# src/storage.py
import csv
import os
from src.models import Employee, Manager, Intern

# Use project-root/data/employees.csv (assuming storage.py is in src/)
CSV_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "employees.csv")

def _safe_get(row, key, default=""):
    return (row.get(key) or default).strip()

def load_employees():
    employees = []
    if not os.path.exists(CSV_PATH):
        return employees

    with open(CSV_PATH, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # safe parsing + strip whitespace
            role = _safe_get(row, "role", "employee").lower()
            emp_id_raw = _safe_get(row, "emp_id", "")
            salary_raw = _safe_get(row, "salary", "0")
            name = _safe_get(row, "name", "")
            department = _safe_get(row, "department", "")
            join_date = _safe_get(row, "join_date", None)

            # parse numeric fields with fallback
            try:
                emp_id = int(emp_id_raw)
            except ValueError:
                # skip invalid rows or continue with 0 / log error
                continue

            try:
                salary = float(salary_raw)
            except ValueError:
                salary = 0.0

            # choose correct class
            if "manager" in role:
                e = Manager(emp_id, name, "Manager", salary, department, join_date)
            elif "intern" in role:
                e = Intern(emp_id, name, "Intern", salary, department, join_date)
            else:
                e = Employee(emp_id, name, "Employee", salary, department, join_date)

            employees.append(e)
    return employees

def save_employees(employee_list):
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)

    with open(CSV_PATH, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ["emp_id", "name", "role", "salary", "department", "join_date"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for e in employee_list:
            writer.writerow(e.to_dict())
