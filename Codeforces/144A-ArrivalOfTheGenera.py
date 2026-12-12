n = int(input())
a = list(map(int, input().split()))
max_height = max(a)
min_height = min(a)
max_pos = a.index(max_height)
min_pos = n - 1 - a[::-1].index(min_height)
answer = max_pos + (n - 1 - min_pos)
if max_pos > min_pos:
    answer -= 1
print(answer)
