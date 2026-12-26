with open('notes.txt', 'a', encoding='utf-8') as file:
    while True:
        notes_user = input('Введите вашу заметку: ')
        if notes_user == "СТОП":
            break
        else:
            file.write(f'{notes_user}\n')
