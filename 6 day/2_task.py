def ask_number(question):
    while True:
        try:
            return float(input(question).replace(',', '.'))
        except ValueError:
            print('Ошибка: введите число, например 5 или 3.5.')


def divider():
            first_number = ask_number('Введите первое число: ')
            second_number = ask_number('Введите второе число: ')
            
            try:
                result = first_number / second_number
            except ZeroDivisionError:
                print('На ноль делить нельзя.')
            else:
                print(f'Ответ: {first_number:g} / {second_number:g} = {result:g}')
                

divider()
