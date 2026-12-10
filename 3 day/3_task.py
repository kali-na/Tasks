# Задача 4
# Кортеж -> (max, min)
# Если нет чисел -> (None, None)

def min_max(*numbers):
    return max(numbers, default=None), min(numbers, default=None)

print(min_max(1, 2, 3, 4))
    
