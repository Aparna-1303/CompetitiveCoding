t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    if y >= x:
        print(0)
    else:
        print(x - y)
