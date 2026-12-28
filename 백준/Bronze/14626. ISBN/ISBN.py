import sys
input = sys.stdin.readline

ISBN = input().strip()

sum = 0
idx = 0

for i in range(0, len(ISBN)):
    if '0' <= ISBN[i] <= '9':
        num = int(ISBN[i])
        sum += num if i % 2 == 0 else num * 3
    else:
        idx = i

w = 1 if idx % 2 == 0 else 3

for i in range(0, 10):
    if(sum + i * w) % 10 == 0:
        print(i)
        break