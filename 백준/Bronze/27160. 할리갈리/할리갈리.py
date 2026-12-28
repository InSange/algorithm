import sys
input = sys.stdin.readline 

N = int(input())
dic = {}

for _ in range(N):
    name, score = input().split()
    dic[name] = dic.get(name, 0) + int(score)

print("YES" if 5 in dic.values() else "NO")
