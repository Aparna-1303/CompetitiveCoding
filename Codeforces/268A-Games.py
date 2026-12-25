n = int(input())
home = []
guest = []
for i in range(n):
    h, g = map(int, input().split())
    home.append(h)
    guest.append(g)
k = 0
for i in range(n):
    for j in range(n):
        if i != j:
            if home[i] == guest[j]:
                k += 1
print(k)
