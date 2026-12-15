class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.basic_salary = salary

    def calculate_salary(self):
        return self.basic_salary


class Developer(Employee):
    def calculate_salary(self):
        bonus = self.basic_salary * 20 / 100
        return self.basic_salary + bonus


class Manager(Employee):
    def calculate_salary(self):
        bonus = self.basic_salary * 30 / 100
        return self.basic_salary + bonus


class Intern(Employee):
    def calculate_salary(self):
        return self.basic_salary + 2000


e1 = Developer("Kavin", 30000)
e2 = Manager("Arun", 40000)
e3 = Intern("Rahul", 10000)

employees = [e1, e2, e3]

for i in employees:
    print(i.name, i.calculate_salary())
