
tal = [1, 2, 3, 4, 5, 6]
grans = 16

kvadrerade_tal = list(map(lambda x: x ** 2, tal))
filtrerade_tal = list(filter(lambda x: x > grans, kvadrerade_tal))

print(filtrerade_tal)