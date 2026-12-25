def SumOfTheList(number):
    return [int(num) for num in user_number]
    
user_number = input().split()
print(f'Сумма чисел в списке: {sum(SumOfTheList(user_number))}')
