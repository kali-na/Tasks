def LenWords(words):
    return {word: len(word) for word in words}

words = ["кот", "собака", "мышь", "слон"]

print(LenWords(words))
