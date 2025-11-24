📌 Employee Management System (Python – OOP Project)

A beginner-friendly yet professional Employee Management System built using Python and Object-Oriented Programming (OOP).
This project includes a modular structure, CSV storage, salary calculations, CLI menu, and test cases.

🚀 Features
👔 Employee Management

Add new employee

Update existing employee

Delete employee

Search by ID or name

View all employees

💰 Salary Management

Base Employee: fixed salary

Manager: salary + bonus percentage

Intern: fixed salary (no bonus)

📁 Storage

Stores data in data/employees.csv

Auto loads employees on startup

Saves changes on exit

🧱 OOP Concepts Used

Abstraction: BaseEmployee abstract class

Inheritance: Manager & Intern extend Employee

Encapsulation: Private salary __salary

Polymorphism: calculate_salary() overridden in subclasses

📂 Project Structure
employee-management/
│
├── src/
│   ├── models.py        # Employee classes & business logic
│   ├── storage.py       # CSV load & save functionality
│   ├── app.py           # Main CLI application
│   └── __init__.py
│
├── data/
│   └── employees.csv    # Auto-created on save
│
├── tests/
│   ├── test_models.py   # Unit tests for model classes
│   └── __init__.py
│
├── README.md            # Project documentation
├── .gitignore
└── requirements.txt (optional)

🛠 How to Run the Project
1️⃣ Navigate to project root
cd D:\project\employee-management

2️⃣ Run the program

Be sure to run using -m (correct import path):

python -m src.app


You will see:

========= Employee Management =========
1. Add Employee
2. Update Employee
3. Delete Employee
4. View All
5. Search
6. Calculate Salary
7. Save & Exit

🧪 Running Tests

Run model tests:

python -m tests.test_models


Expected output:

tests passed

🧠 Key Concepts Explained
🔹 Abstraction

BaseEmployee is an abstract class with calculate_salary() defined as an abstract method.

🔹 Encapsulation

Salary is private:

self.__salary


Interactions only through getters/setters.

🔹 Inheritance

Manager & Intern inherit from Employee and override methods.

🔹 Polymorphism

Different versions of calculate_salary()

Employee → base salary

Manager → salary + bonus

Intern → base salary

🔮 Future Improvements (Optional)

SQLite database instead of CSV

Flask or FastAPI web interface

User authentication

Logging system

GUI app using Tkinter or PyQt

If you want any of these upgrades, ask and I’ll generate the code for you.

👤 Author

Nowhith Syed
Python | Data Analytics | Software Development