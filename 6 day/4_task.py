def find_file():
    while True:
        file_user = input('Введите имя файла: ')
        try:
            with open(file_user, 'r', encoding='utf-8') as file:
                content = file.read()
        except FileNotFoundError:
            print('Такого файла не существует!')
        else:
            return content


print(find_file())
