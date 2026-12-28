import sys
input = sys.stdin.readline

num = 0

for i in range(3):
    s = input().strip()
    if(s.isdigit()):
        num = int(s)
    num += 1

if(num % 3 == 0 and num % 5 == 0):
    print("FizzBuzz")
elif(num % 3 == 0):
    print("Fizz")
elif(num % 5 == 0):
    print("Buzz")
else:
    print(num)