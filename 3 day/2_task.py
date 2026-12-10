def greet(name, greeting='Привет', punctuatuin='!'):
    return f'{greeting}, {name}{punctuatuin}'


print(greet('Денис'))
print(greet(greeting='Салем', name='Саша'))
