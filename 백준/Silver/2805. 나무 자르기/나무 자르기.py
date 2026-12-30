import sys
input = sys.stdin.readline
write = sys.stdout.write

N, M = map(int, input().split())

l = list(map(int, input().split()))

left = 0
right = max(l)
ans = 0

while left <= right:
    mid = (left + right) // 2

    total = 0
    for i in l:
        total += (i - mid) if i > mid else 0

    if total >= M:
        ans = mid
        left = mid + 1
    else:
        right = mid - 1

print(ans)