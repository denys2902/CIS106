class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    def compute_tuition(self):
        rates = {'I': 250, 'O': 500, 'X': 800, 'G': 250}
        return self.credits * rates[self.district_code]

students = [Student('John', 'Smith', 'I', 12),
            Student('Anna', 'Brown', 'O', 12),
            Student('Alex', 'Jones', 'X', 12),
            Student('Maria', 'Davis', 'G', 12)]
for student in students:
    print(student.first_name, student.last_name)
    print('District:', student.district_code, '| Credits:', student.credits)
    print(f'Tuition: ${student.compute_tuition():,.2f}')
