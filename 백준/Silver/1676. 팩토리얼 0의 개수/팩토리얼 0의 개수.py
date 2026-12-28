import sys
input = sys.stdin.readline

n = int(input())
fac = 1

for i in range(1, n + 1):
    fac *= i

ans = 0

while True:
    if fac % 10 == 0:
        ans += 1
        fac //= 10
    else:
        break
    
print(ans)