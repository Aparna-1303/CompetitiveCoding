t = int(input())
for _ in range(t):
    x, a, b = map(int, input().split())
    points = a * 1 + b * 2
    if points >= x:
        print("Qualify")
    else:
        print("NotQualify")
