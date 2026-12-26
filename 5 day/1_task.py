def AddText(text):
    with open('hello.txt', 'w', encoding='utf-8') as file:
        for word in text:
            file.write(f'{word}\n')
    return text

user_text = input('Введите слова через пробел: ').split()

print('Ваши слова в обратном порядке: ',' '.join(reversed(AddText(user_text))))
