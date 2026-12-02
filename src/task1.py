# week 1 Assessment - Task 1

# employees data
employees = [
    {"id" : 1, "name" : "Arun", "department" : "Sales", "salary" : 30000, "city" : "Chennai"},
    {"id" : 2, "name" : "Priya", "department" : "HR", "salary" : 45000, "city" : "Chennai"},
    {"id" : 3, "name" : "Rahul", "department" : "IT", "salary" : 60000, "city" : "Bangalore"},
    {"id" : 4, "name" : "Divya", "department" : "IT", "salary" : 75000, "City" : "Chennai"},
    {"id" : 5, "name" : "Karthik", "department" : "Finance", "salary" : 90000, "city" : "Mumbai"},
    {"id" : 6, "name" : "Meena", "department" : "Sales", "salary" : 52000, "city" : "Bangalore"},
    {"id" : 7, "name" : "Suresh", "department" : "IT", "salary" : 68000, "city" : "Chennai"},
    {"id" : 8, "name" : "Anitha", "department" : "HR", "salary" : 48000, "city" : "Mumbai"}
]

# 1. bonus function with default rate
def bonus(salary, rate = 0.1, *extras, **options):
    result = salary * rate + sum(extras)

    # if cap is given, the result should not go above it
    if "cap" in options and result > options["cap"]:
        result = options["cap"]

    return result

print("Bonus :", bonus(50000))
print("Bonus with extras :", bonus(50000, 0.2, 500, 300))
print("Bonus with cap :", bonus(50000, 0.2, 500, 300, cap = 10000))

# 2. custom exception, Employee and Manager classes
class InvalidSalaryError(Exception):
    pass

class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary : {salary}")
        self.name = name
        self.salary = salary

    # salary is monthly, so yearly salary is 12 times
    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"{self.name} earns {self.salary} per month"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    # override get_details from Employee
    def get_details(self):
        return f"{self.name} (Manager) earns {self.salary} per month and leads {self.team_size} people"

emp = Employee("Arun", 30000)
boss = Manager("Divya", 75000, 5)
print(emp.get_details(), "| yearly:", emp.annual_salary())
print(boss.get_details(), "| yearly:", boss.annual_salary())

# 3. list comprehension, map with lamba, filter
above_50000 = [e["name"] for e in employees if e["salary"] > 50000]
print("Above 50000 :", above_50000)

# 10% raise
new_salaries = list(map(lambda e: round(e["salary"] * 1.1), employees))
print("After 10% raise :", new_salaries)

# only Chennai employees
chennai = list(filter(lambda e: e.get("city") == "Chennai", employees))
chennai_names = [e["name"] for e in chennai]
print("Chennai :", chennai_names)

# 4. for loop with continue and break
# employees data has no salary 0
salaries = [30000, 0, 45000, 60000, 90000, 52000]

for s in salaries:
    if s == 0:
        print("Skipping salary 0")
        continue
    print("Salary :", s)
    if s > 85000:
        print("First salary above 85000, stopping")
        break

# 5. catch the custom error with try / except / finally
try:
    bad = Employee("Test", -500)
except InvalidSalaryError as e:
    print("Error :", e)
finally:
    print("Transaction finished")