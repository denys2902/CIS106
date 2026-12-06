students = {'John': 85, 'Alex': 92, 'Maria': 88, 'David': 76, 'Anna': 95}
print(f"{'Student':<15}{'Grade':>10}")
for name, grade in students.items():
    print(f'{name:<15}{grade:>10}')
average = sum(students.values()) / len(students)
print(f"{'Class Average':<15}{average:>10.2f}")
