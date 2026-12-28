a = int(input())
b = input()

h = 0
for i in range(a):
    h += (ord(b[i]) - 96) * (31**i) % 1234567891

print(h)