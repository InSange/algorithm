a = int(input())
b = input()

h = 0
for i in range(a):
    h += (ord(b[i]) - 96) * (31**i)

print(h % 1234567891)