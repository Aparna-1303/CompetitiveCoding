t = int(input())
for _ in range(t):
    a, b, c, d = map(int, input().split())
    one = max(a, b)
    two = max(c, d)
    print(one + two)
