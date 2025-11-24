from src.models import Employee, Manager

def test_employee_salary():
    e=Employee(1,"Aman","Employee",10000,"IT")
    assert e.get_salary() == 10000
    assert e.calculate_salary() == 10000

def test_manager_bonus():
    m=Manager(2,"Ayera","Manager",20000,"IT",bonus_pct=0.1)
    assert int(m.calculate_salary()) == 22000

if __name__ == "__main__":
    test_employee_salary()
    test_manager_bonus()
    print("tests passes")
