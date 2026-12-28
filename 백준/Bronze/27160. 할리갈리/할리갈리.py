N = int(input())

dic = {}

for i in range(N):
    name, score = input().split()
    if name in dic:
        dic[name] += int(score)
    else:
        dic[name] = int(score)

flag = False
for k, v in dic.items():
    if v == 5:
        flag = True
        break;

print("YES" if flag else "NO")