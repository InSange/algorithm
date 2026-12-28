import sys
input = sys.stdin.readline

N, K = map(int, input().split())

ans = 1
for i in range(K):
    ans *= (N-i)

for i in range(K, 1, -1):
    ans /= i

print(int(ans))