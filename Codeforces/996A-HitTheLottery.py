n = int(input())
count = 0
notes = [100, 20, 10, 5, 1]
for i in notes:
    count += n // i
    n %= i
print(count)
