import sys
input = sys.stdin.readline

def compare(n1, n2):
    return sum(x != y for x, y in zip(n1, n2))

T = int(input())

for _ in range(T):
    N = int(input())
    arr = input().split()

    if N > 32:
        print(0)
        continue

    ans = 12
    for i in range(N):
        for j in range(i + 1, N):
            for k in range(j + 1, N):
                val = compare(arr[i], arr[j]) + compare(arr[j], arr[k]) + compare(arr[k], arr[i])
                ans = min(ans, val)
    print(ans)