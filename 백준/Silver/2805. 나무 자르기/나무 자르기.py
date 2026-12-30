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

    sum = 0
    for i in l:
        sum += (i - mid) if i > mid else 0

    if sum >= M:
        ans = mid
        left = mid + 1
    else:
        right = mid - 1

print(ans)