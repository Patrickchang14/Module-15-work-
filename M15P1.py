#M15P1 Module 15 Patrick Chang 12/16/2026

#declare variables
class Employee:
    def __init__(self, first, last, salary):
        self.first = first
        self.last = last
        self.salary = salary
        self.email = first + "." + last + "@company.com"

    def bonus(self, rate):
        b = self.salary * rate
        return b


class Manager(Employee):
    def long_term_bonus(self):
        lt_bonus = self.salary * 0.40
        return lt_bonus


#dictionary
emp1 = Employee("Patrick", "Chang", 50000)
emp2 = Employee("Bob", "Smith", 60000)

mgr1 = Manager("Rick", "Grimes", 80000)
mgr2 = Manager("Ryan", "Fisher", 90000)

#outputs
print("Employee 1:", emp1.first, emp1.last)
print("Salary:", emp1.salary)
print("Bonus:", emp1.bonus(0.10))
print()

print("Employee 2:", emp2.first, emp2.last)
print("Salary:", emp2.salary)
print("Bonus:", emp2.bonus(0.15))
print()

print("Manager 1:", mgr1.first, mgr1.last)
print("Salary:", mgr1.salary)
print("Regular Bonus:", mgr1.bonus(0.10))
print("Long Term Bonus:", mgr1.long_term_bonus())
print()

print("Manager 2:", mgr2.first, mgr2.last)
print("Salary:", mgr2.salary)
print("Regular Bonus:", mgr2.bonus(0.15))
print("Long Term Bonus:", mgr2.long_term_bonus())