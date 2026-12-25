x1, x2, x3 = map(int, input().split())
a = [x1, x2, x3]
a.sort()
answer = (a[1] - a[0]) + (a[2] - a[1])
print(answer)
