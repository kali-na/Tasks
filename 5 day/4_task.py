with open('notes.txt', 'r', encoding='utf-8') as file:
    choice = 0
    for num, text in enumerate(file):
        choice += 1
    print(f'В файле строк: {choice}')
    
file.close()
