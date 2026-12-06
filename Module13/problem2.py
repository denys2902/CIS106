students = {'John': [85, 90, 87], 'Alex': [92, 88, 95], 'Maria': [88, 91, 89], 'David': [76, 80, 84], 'Anna': [95, 94, 98]}

def class_averages(students):
    averages = []
    for i in range(3):
        total = sum(grades[i] for grades in students.values())
        averages.append(total / len(students))
    return averages

print(f"{'Student':<15}{'Average':>10}")
for name, grades in students.items():
    average = sum(grades) / len(grades)
    print(f'{name:<15}{average:>10.2f}')
print('\nClass Grade Averages')
for i, average in enumerate(class_averages(students)):
    print(f'Grade {i + 1}: {average:.2f}')
