w, h, m, n = map(int, input().split())

x = [0] + list(map(int, input().split())) + [w]
y = [0] + list(map(int, input().split())) + [h]

a = []
b = []

for i in range(len(x) - 1):
    a.append(x[i + 1] - x[i])

for i in range(len(y) - 1):
    b.append(y[i + 1] - y[i])

ans = []

for i in a:
    for j in b:
        ans.append(i * j)

ans.sort(reverse=True)

print(ans[0], ans[1])