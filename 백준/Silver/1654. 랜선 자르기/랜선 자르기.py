import sys
input = sys.stdin.readline
write = sys.stdout.write

N, K = map(int, input().split())

l = [int(input()) for _ in range(N)]

left = 1
right = max(l)
ans = 0

while(left <= right):
    mid = (left + right) // 2

    s = 0
    for i in l:
        s += i//mid

    if s >= K:
        ans = mid
        left = mid + 1
    else:
        right = mid - 1

print(ans)