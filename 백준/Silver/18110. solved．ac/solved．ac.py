import sys
input = sys.stdin.readline

def func_round(num):
    return int(num + 0.5)

n = int(input())

if n == 0:
    print(0)
else:
    arr = [int(input()) for _ in range(n)]
    arr.sort()

    per = func_round(n * 0.15)
    remain = arr[per:n-per]
    ans = sum(remain) / len(remain)
    print(func_round(ans))
