def Negative(list):
    return [0 if number < 0 else number for number in list]

list_user = [3, -1, 4, -5, 9]

print(f'Все отрицательные числа, заменены на 0: {Negative(list_user)}')
