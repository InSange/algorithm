import sys
input = sys.stdin.readline
write = sys.stdout.write

M = int(input())
S = 0

for _ in range(M):
    cmd = input().split()
    op = cmd[0]

    if op == "add":
        S |= 1 << int(cmd[1])
    elif op == "remove":
        S &= ~(1 << int(cmd[1]))
    elif op == "check":
        write("1\n" if S & (1 << int(cmd[1])) else "0\n")
    elif op == "toggle":
        S ^= 1 << int(cmd[1])
    elif op == 'all':
        S = (1 << 21) - 1
    else:
        S = 0