with open('notes.txt', 'r', encoding='utf-8') as file:
    choice = 0
    for i in file:
        choice += int(i)
    
    print(choice)
