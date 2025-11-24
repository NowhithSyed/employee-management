from abc import ABC, abstractmethod
from datetime import datetime

class BaseEmployee(ABC):
    total_employees = 0
    def __init__(self, emp_id: int, name: str, role: str, salary: float, department: str,join_date: str=None):
        self.emp_id = int(emp_id)
        self.name = str(name)
        self.role = str(role)
        self.__salary = float(salary)
        self.department = str(department)
        self.join_date = join_date or datetime.today().strftime("%Y-%m-%d")
        BaseEmployee.total_employees += 1

    @abstractmethod
    def calculate_salary(self):
        pass
    def get_salary(self):
        return self.__salary
    
    def set_salary(self,new_salary):
        new_salary=float(new_salary)
        if new_salary<0:
            raise ValueError("Salary cannot be negative")
        self.__salary = new_salary

    def to_dict(self):
        return{
            "emp_id" : self.emp_id,
            "name" : self.name,
            "role" : self.role,
            "salary" : self.get_salary(),
            "department" : self.department,
            "join_date" : self.join_date
        }
    
class Employee(BaseEmployee):
    def calculate_salary(self):
        return self.get_salary()
    
class Manager(Employee):
    def __init__(self,emp_id,name,role,salary,department,join_date=None, bonus_pct=0.15):
        super().__init__(emp_id,name,role,salary,department,join_date)
        self.bonus_pct=float(bonus_pct)

    def calculate_salary(self):
        return self.get_salary() * (1+self.bonus_pct)
    
class Intern(Employee):
    def __init__(self,emp_id,name,role,salary,department,join_date=None, duration_months=3):
        super().__init__(emp_id,name,role,salary,department,join_date)
        self.duration_months=int(duration_months)

    def calculate_salary(self):
        return self.get_salary()
    
