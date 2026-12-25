def AddNumber(numbers):
    return [int(num) for num in numbers]

user_num = input().split()
print(AddNumber(user_num))
