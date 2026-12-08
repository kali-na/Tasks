def max_of_three(a, b, c):
    avg = [a, b, c]
    avg.sort()
    return avg[-1]

print(max_of_three(1, 4, 2))
