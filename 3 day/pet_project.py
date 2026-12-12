#Кот увидел кота. Кот подошёл к коту, а кот убежал.Пёс спал. Пёс проснулся, пёс залаял, пёс убежал.Мир! Мир? Мир... Привет, мир. Привет, привет!Слон стоял. Слон пошёл. Слон пришёл.Дом, дом, дом — три раза дом.

import pymorphy3
morph = pymorphy3.MorphAnalyzer()

print('----- Парсер текста -----')
text = input('Введите текст: ')

for ch in ".,!?;:-—\"'()[]{'":
    text = text.replace(ch, ' ')

words = text.lower().split()

counts = {}

for word in words:
    word = morph.parse(word)[0].normal_form
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

countss = sorted(counts)
print(countss)
print('-------- Вывод ----------')

for word, count in sorted(counts.items(), key=lambda x: x[1]):
    if count > 1:
        print(f'Слово: {word}, встречалось в тексте - {count} раз.')
