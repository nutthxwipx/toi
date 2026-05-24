n = int(input())

count = 0

for i in range(n):
    ch = input()

    if ch in "AEIOU":
        count += 1

print(count)