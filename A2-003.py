n = int(input())
h = list(map(int, input().split()))

c = 0

for i in range(n):
    if i == 0:
        if h[i] > h[i + 1]:
            c += 1
    elif i == n - 1:
        if h[i] > h[i - 1]:
            c += 1
    else:
        if h[i] > h[i - 1] and h[i] > h[i + 1]:
            c += 1

print(c)