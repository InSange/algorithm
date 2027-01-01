N, M, B = map(int, input().split())

l = [0] * 257
t, h = (999999999999, 0)

for _ in range(N):
    for i in map(int, input().split()):
        l[i] += 1

for target in range(257):
    build = 0
    destroy = 0

    for i in range(257):
        if l[i] == 0:
            continue

        if target > i:
            build += (target - i) * l[i]
        elif target < i:
            destroy += (i - target) * l[i]

    if((B - build + destroy) < 0):
        continue

    gap = build + (destroy*2)
    if gap < t:
        t = gap
        h = target
    elif gap == t:
        h = max(h, target)

print(t, h)
    