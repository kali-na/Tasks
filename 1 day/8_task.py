evaluations = {
    'Алия': [5, 4, 5],
    'Данияр': [3, 4, 4]
}

for name, i in evaluations.items():
    print(f'Средний балл {name}: {sum(i) / len(i)}')
  
