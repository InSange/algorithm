import sys
input = sys.stdin.readline
write = sys.stdout.write

def Solve():
    if n in l:
        return 1
    for a in l:
        if n - a in l:
            return 2
    for a in l:
        for b in l:
            if n - a - b in l:
                return 3
    return 4

n = int(input())
l = set(x*x for x in range(1, int(n ** 0.5) + 1))

print(Solve())