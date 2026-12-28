l = list(map(int, input().split()))

flag = 0 # 1 : ascending, 2 : descending, 3 : mixd

for i in range(1, len(l)):
    if flag == 0:
        flag = 1 if l[i] > l[i-1] else 2
    elif flag == 1:
        flag = 3 if l[i] < l[i-1] else 1
    elif flag == 2:
        flag = 3 if l[i] > l[i-1] else 2

print("ascending" if flag == 1 else("descending" if flag == 2 else "mixed") )