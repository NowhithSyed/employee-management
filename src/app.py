from src.storage import load_employees, save_employees
from src.models import Employee, Manager, Intern

def find_By_id(emp_list, emp_id):
    for e in emp_list:
        if e.emp_id == emp_id:
            return e
    return None

def show_all(emp_list):
    if not emp_list:
        print("Np employeed found.")
        return
    for e in emp_list:
        d=e.to_dict()
        print(f"ID: {d['emp_id']}, Name: {d['name']}, Role: {d['role']}, Salary: {d['salary']}, Dept: {d['department']}, Joined: {d['join_date']}")
def add_employee(emp_list):
    try:
        emp_id_input= int(input("Employee ID:  ").strip())
        if not emp_id_input:
            print("ID cannot be blank.")
            return
        emp_id = int(emp_id_input)
        if find_By_id(emp_list, emp_id):
            print("ID already exists")
            return
        name=input("Name: ").strip()
        if not name:
            print("Name cannot be blank.")
            return
        
        role = input("Role(Employee/Manager/Intern): ").strip().lower()
        salary_input = input("Salary: ").strip()
        if not salary_input:
            print("Salary cannot be blank.")
            return
        salary = float(salary_input)
        
        dept = input("Department : ").strip() or "General"

        if role == "manager":
            bonus_pct = input("Bonus pct (e.g. 0.15) [default 0.15]: ").strip() or 0.15
            e = Manager(emp_id, name, "Manager", salary, dept, bonus_pct=float(bonus_pct))
        elif role == "intern":
            duration = input("Duration months (default 3): ").strip() or 3
            e = Intern(emp_id, name, "Intern", salary, dept, duration_months=duration)
        else:
            e = Employee(emp_id, name, "Employee", salary, dept)
        
        emp_list.append(e)
        print("Employee added Successfully")
    
    except ValueError:
        print("Invalid numeric value for ID, salary or bonus.")
    except Exception as ex:
        print("Error: ",ex)
def update_employee(emp_list):
    try:
        emp_id=int(input("enter the ID to update: ").strip())
        e= find_By_id(emp_list,emp_id)
        if not e:
            print("Not found.")
            return
        print("Leave blank to keep existing.")
        new_name = input(f"Name[{e.name}]: ").strip() or e.name
        new_role = input(f"Role[{e.role}]: ").strip() or e.role
        new_salary_raw = input(f"Salary [{e.get_salary()}]: ").strip()
        new_dept = input(f"Department [{e.department}]: ").strip() or e.department

        e.name=new_name
        e.role = new_role
        if new_salary_raw:
            e.set_salary(float(new_salary_raw))
        e.department = new_dept

        if isinstance(e,Manager):
            new_bonus = input(f"Bonus pct [{getattr(e, 'bonus_pct', 0.15)}]: ").strip()
            if new_bonus:
                e.bonus_pct = float(new_bonus)
        print("Employee updated")
    except ValueError:
        print("Invalid numeric input.")
    except Exception as ex:
        print("Error:", ex)

def delete_employee(emp_list):
    try:    
        emp_id=int(input("Enter the ID delete: ").strip())
        e = find_By_id(emp_list,emp_id)
        if not e:
            print("NOT FOUND.")
        confirm = input(f"Are you sure you want to delete {e.name} (ID {e.emp_id})? (y/n): ").strip().lower()   
        if confirm == 'y':
            emp_list.remove(e)
            print("Deleted")
        else:
            print("Deletion cancelled.")
    except ValueError:
        print("Invalid ID.")
    except Exception as ex:
        print("Error:", ex)

def search_employee(emp_list):
    q = input("Search by name or id: ").strip()
    if not q:
        print("Enter a search query.")
        return
    if q.isdigit():
        e=find_By_id(emp_list,int(q))
        if e:
            print(e.to_dict())
            return
    results =[x for x in emp_list if q.lower() in x.name.lower()]
    if results:
        for r in results:
            print(r.to_dict())
    else:
        print("No matches")
def calculate_salary(emp_list):
    try:
        emp_id = int(input("Enter ID: ").strip())
        e = find_By_id(emp_list, emp_id)
        if e:
            print("Calculated salary:", e.calculate_salary())
        else:
            print("Not found.")
    except:
        print("Invalid input.")

def main():
    employees = load_employees()
    print("Loaded", len(employees), "employees.")
    while True:
        print("\n========= Employee Management =========")
        print("1. Add Employee")
        print("2. Update Employee")
        print("3. Delete Employee")
        print("4. View All")
        print("5. Search")
        print("6. Calculate Salary (by ID)")
        print("7. Save & Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_employee(employees)
        elif choice == "2":
            update_employee(employees)
        elif choice == "3":
            delete_employee(employees)
        elif choice == "4":
            show_all(employees)
        elif choice == "5":
            search_employee(employees)
        elif choice == "6":
            calculate_salary(employees)
        elif choice == "7":
            save_employees(employees)
            print("Saved. Exiting.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()