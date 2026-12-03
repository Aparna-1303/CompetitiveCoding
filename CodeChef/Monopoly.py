t = int(input())
for _ in range(t):
    li = list(map(int, input().split()))
    greatest = max(li)
    if greatest > (sum(li) - greatest):
        print("YES")
    else:
        print("NO")
