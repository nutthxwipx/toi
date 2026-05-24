num = int(input())
op = input()

rev = int(str(num)[::-1])

if op == '+':
    result = num + rev
    print(f"{num} + {rev} = {result}")
elif op == '*':
    result = num * rev
    print(f"{num} * {rev} = {result}")