# Base class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print(f"Name: {self.name}, Age: {self.age}")


# Derived class (inherits from Person)
class Employee(Person):
    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.salary = salary

    def display_employee(self):
        print(f"Employee ID: {self.employee_id}, Salary: {self.salary}")


# Manager class (inherits from Employee)
class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display_manager(self):
        print(f"Department: {self.department}")

    # Combined display method
    def display_all(self):
        self.display_person()
        self.display_employee()
        self.display_manager()


# Create object of Manager
mgr = Manager("Adii", 30, 101, 50000, "IT")

# Display all details
mgr.display_all()


# ----------output------
# Name: Adii, Age: 30
# Employee ID: 101, Salary: 50000
# Department: IT