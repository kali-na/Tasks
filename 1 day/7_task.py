first_cost = {
    'Вареники': 230,
    'Пельмени': 342,
    'Сок': 50
}

second_cost = {
    'Печенье': 320,
    'Лапша': 150,
    'Сок': 50
}

all_price = {**first_cost, **second_cost}

print(all_price)
