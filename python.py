def sqrt(n):
    i = 0
    while i * i <= n:
        i += 1
    return i - 1

print(sqrt(10))