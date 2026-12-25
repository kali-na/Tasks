def OnlyEvenNumbers(list):
    return [number for number in list if number % 2 == 0]

user_list = [7, 2, 9, 4, 1, 8]
print(f'Только четные числа: {OnlyEvenNumbers(user_list)}')
