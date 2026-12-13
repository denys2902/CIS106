class Employee:
    """Store employee information and calculate the regular bonus."""

    def __init__(self, first_name, last_name, salary):
        # Initialize the employee's name and salary.
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def compute_bonus(self, rate):
        # Compute the employee's regular bonus using the given rate.
        return self.salary * rate


class Manager(Employee):
    """A manager is an employee with an additional long-term bonus."""

    def long_term_bonus(self):
        # A manager's long-term bonus is 40 percent of the salary.
        return self.salary * 0.40


def display_people(people, rate):
    # Print employee and manager information in aligned columns.
    print(f"{'Name':<20}{'Position':<12}{'Salary':>14}{'Bonus':>14}{'Long-term':>15}")
    print("-" * 75)
    for person in people:
        name = f"{person.first_name} {person.last_name}"
        salary = f"${person.salary:,.2f}"
        bonus = f"${person.compute_bonus(rate):,.2f}"
        if isinstance(person, Manager):
            position = "Manager"
            long_term = f"${person.long_term_bonus():,.2f}"
        else:
            position = "Employee"
            long_term = "N/A"
        print(f"{name:<20}{position:<12}{salary:>14}{bonus:>14}{long_term:>15}")


def main():
    # Create two Employee objects and two Manager objects.
    employees = [
        Employee("John", "Smith", 50000),
        Employee("Anna", "Brown", 60000),
        Manager("Alex", "Jones", 80000),
        Manager("Maria", "Davis", 95000)
    ]
    print("Employee and Manager Bonuses (regular bonus rate: 10%)")
    print()
    display_people(employees, 0.10)


if __name__ == "__main__":
    main()
