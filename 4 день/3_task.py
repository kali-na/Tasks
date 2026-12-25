# a = [num.upper() for num in list_words if len(num) > 4]
# print(a)

def LongWord(list):
    return [word.upper() for word in list if len(word) > 4]

list_words = ['Дом', 'Собака', 'Семья', 'Работа']
print(f'Слова, которые больше 4-х символов: {LongWord(list_words)}')
