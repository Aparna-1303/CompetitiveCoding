t = int(input())
for _ in range(t):
    n = int(input())
    min_cars = n // 4
    if n % 4 == 0:
        print(min_cars)
    else:
        print(min_cars + 1)
