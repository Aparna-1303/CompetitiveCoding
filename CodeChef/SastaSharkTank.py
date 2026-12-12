t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    if a * 2 > b:
        print("First")
    elif a * 2 < b:
        print("Second")
    else:
        print("Any")
