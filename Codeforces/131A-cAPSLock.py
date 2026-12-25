s = input()
if s.isupper() or (len(s) == 1 and s.islower() or s[1:].isupper()):
    s = s.swapcase()
print(s)
