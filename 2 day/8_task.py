def factorial(n):
    count = 1
    for i in range(1, n):
        count = count * (i + 1)
    return count

print(factorial(5))

