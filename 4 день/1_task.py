def ListOfNumbers():
    return [number for number in range(1, 11)]

def AListOfNumberInCubeForm():
    return [numbers ** 3 for numbers in ListOfNumbers()]

print(f'Список чисел: {ListOfNumbers()}')
print(f'Список чисел в кубе: {AListOfNumberInCubeForm()}')
