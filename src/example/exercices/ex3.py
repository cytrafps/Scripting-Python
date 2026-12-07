n = 5
reines = []

def possible(col):
    for l, c in enumerate(reines):
        if c == col or abs(c - col) == len(reines) - l:
            return False
    return True

def resoudre():
    if len(reines) == n:
        return True
    for col in range(n):
        if possible(col):
            reines.append(col)
            if resoudre():
                return True
            reines.pop()
    return False

resoudre()
for c in reines:
    print(". " * c + "Q " + ". " * (n - c - 1))