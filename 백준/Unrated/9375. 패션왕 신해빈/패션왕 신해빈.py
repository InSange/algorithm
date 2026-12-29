import sys
input = sys.stdin.readline
write = sys.stdout.write


T = int(input())

for _ in range(T):
    N = int(input())
    wear = {}

    for _ in range(N):
        name, category = input().split()
        if category in wear:
            wear[category].append(name)
        else:
            wear[category] = [name]

    total = 1
    for category in wear.keys():
        total *= (len(wear[category]) + 1)
    print(total - 1)