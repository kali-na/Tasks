with open('notes.txt', 'r', encoding='utf-8') as file:
    print(f'В вашем файле: ')
    for num, text in enumerate(file):
        print(f'№{num + 1} - {text}', end='')
