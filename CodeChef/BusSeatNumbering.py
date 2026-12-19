t = int(input())
for _ in range(t):
    n = int(input())
    if n >= 1 and n <= 15:
        if n > 10:
            print("Lower Single")
        else:
            print("Lower Double")
    else:
        if n > 25:
            print("Upper Single")
        else:
            print("Upper Double")
