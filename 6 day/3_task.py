def correct_number():
    while True:
        try:
            user_number = float(input('Введите любое число: ').replace(',', '.'))
        except ValueError:
            print('Ошибка, введите число, например 5 или 3.5!')
        else:
            print(f'Правильно! Вы ввели число: {user_number:g}')
            break


correct_number()
