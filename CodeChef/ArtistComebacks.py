t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    comebacks = 0
    for i in range(n - 1):
        if a[i] != a[i + 1] and a[i] in a[i + 1:]:
            comebacks += 1
    print(comebacks)
