class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def compute_bonus(self, rate):
        return self.salary * rate

employee = Employee('John', 'Smith', 50000)
print('Employee:', employee.first_name, employee.last_name)
print(f'Salary: ${employee.salary:,.2f}')
rate = float(input('Enter bonus rate (example 0.10): '))
print(f'Bonus: ${employee.compute_bonus(rate):,.2f}')
