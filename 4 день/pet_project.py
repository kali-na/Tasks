def AllStudents(student):
    return [student['name'] for student in students]

def ExcellentStudents(student):
    return [student['name'] for student in students if student['grade'] == 5]

def PoorStudents(student):
    return [student['name'] for student in students if student['grade'] < 3]

def AverageScore(student):
    return sum(score['grade'] for score in students) / len(students)

def CapsNames(student):
    return [student['name'].upper() for student in students]

students = [
    {'name': 'Алия', 'grade': 5},
    {'name': 'Данияр', 'grade': 3},
    {'name': 'Мария', 'grade': 4},
    {'name': 'Игорь', 'grade': 5},
    {'name': 'Анна', 'grade': 2},
]

print('Все участники: ', ', '.join(AllStudents(students)))
print('Отличники: ', ', '.join(ExcellentStudents(students)))
print('Двоечники: ', ', '.join(PoorStudents(students)))
print(f'Средний балл: {AverageScore(students):.1f}')
print(f'Имена капсом: {CapsNames(students)}')


