# Base Class
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


# Full Time Employee
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        super().display_info()
        print("Employee Type: Full Time")
        print("HRA:", self.hra)
        print("DA:", self.da)
        print("Bonus:", self.bonus)
        print("Monthly Salary:", self.calculate_salary())


# Part Time Employee
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print("Employee Type: Part Time")
        print("Hourly Rate:", self.hourly_rate)
        print("Hours Worked:", self.hours_worked)
        print("Monthly Salary:", self.calculate_salary())


# Intern Class
class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

    def display_info(self):
        super().display_info()
        print("Employee Type: Intern")
        print("Fixed Stipend:", self.stipend)
        print("Attendance Factor:", self.attendance_factor)
        print("Monthly Salary:", self.calculate_salary())


# Main Program
employees = [
    FullTimeEmployee("E101", "Riya", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee("E102", "Aman", "HR", 200, 80),
    Intern("E103", "Priya", "Development", 10000, 0.9)
]

total_expenditure = 0

print("\n========== MONTHLY PAYROLL REPORT ==========")

for employee in employees:
    print("\n--------------------------------")
    employee.display_info()

    total_expenditure += employee.calculate_salary()

print("\n--------------------------------")
print("Total Monthly Expenditure: Rs.", total_expenditure)
print("===========================================")