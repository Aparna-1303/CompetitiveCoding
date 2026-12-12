n = int(input())
d = {}
for i in range(n):
    name = input()
    if name not in d:
        print("OK")
        d[name] = 1
    else:
        print(name + str(d[name]))
        d[name] += 1
