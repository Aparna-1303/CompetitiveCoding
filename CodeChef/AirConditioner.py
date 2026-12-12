t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    if max(a, c) <= b:
        print("YES")
    else:
        print("NO")
