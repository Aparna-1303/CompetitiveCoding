t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    frequency = {}
    for x in a:
        frequency[x] = frequency.get(x, 0) + 1
    anonymous = 0
    single = 0
    for x in frequency:
        if frequency[x] == 1:
            single += 1
        else:
            anonymous += frequency[x]
    if single >= 2:
        anonymous += 2
    elif single == 1:
        anonymous += 1
    print(anonymous)
