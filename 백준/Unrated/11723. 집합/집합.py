import sys
input = sys.stdin.readline
write = sys.stdout.write

M = int(input())
S = set()
ALL_SET = set(map(str, range(1, 21)))

for _ in range(M):
    cmd = input().split()
    op = cmd[0]

    if op == "add":
        S.add(cmd[1])
    elif op == "remove":
        S.discard(cmd[1])
    elif op == "check":
        write("1\n" if cmd[1] in S else "0\n")
    elif op == "toggle":
        x = cmd[1]
        if x in S:
            S.remove(x)
        else:
            S.add(x)
    elif op == 'all':
        S = ALL_SET.copy()
    else:
        S.clear()