def count_vowels(text):
    count = 0
    for i in text:
        if i in 'йуеыаоэяию':
            count += 1
    return count

print(count_vowels('Привет как дела что делаешь'))


        
