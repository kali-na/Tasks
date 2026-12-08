students = {}
avg_estimation = 0

print('=== Калькулятор оценок ===')
name_student = input('Введите имя ученика: ')

while True:
    
    lessons_choice = input('\nВведите название предмета, либо напиште "СТОП": ')
    
    if lessons_choice != 'СТОП':
        estimation_student = int(input('Введите оценку, которую хотите поставить: '))
        students[lessons_choice] = estimation_student
        
    else:
        print('\n==============================')
        print(f'Табель ученика: {name_student}')
        print('==============================')
        
        for lessons, estimation in students.items():
            print(f'{lessons}: {estimation}')
            
        print('------------------------------')
        
        for num in students.values():
            avg_estimation += num
            avg = avg_estimation / len(students.values())
        print(f'Средний балл: {avg}')
        
        if avg <= 2:
            print('Уровень: нужно подтянуть')
        elif avg > 2 and avg < 4:
            print('Уровень: Троечник')
        elif avg >= 4 and avg < 5:
            print('Уровень: Хорошист')
        elif avg >= 5:
            print('Уровень: Отличник')
            
        best_result = max(students, key=students.get)
        print(f'Лучший предмет: {best_result, students[best_result]}')
        
        lose_result = min(students, key=students.get)
        print(f'Худний предмет: {lose_result, students[lose_result]}')
