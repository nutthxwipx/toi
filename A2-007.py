n, m = map(int, input().split())

a = []
b = []

for i in range(n):
    x, y = map(int, input().split())
    a.append(x)
    b.append(y)

t = list(map(int, input().split()))

cover = []

for i in range(n):
    s = []

    for j in range(i, n):
        if b[j] <= b[i]:
            s.append(j + 1)

    cover.append(s)

best = []
extra = 10**9

for mask in range(1 << n):
    now = []
    got = set()

    for i in range(n):
        if mask & (1 << i):
            now.append(i + 1)

            for x in cover[i]:
                got.add(x)

    ok = True

    for x in t:
        if x not in got:
            ok = False

    if ok:
        e = len(got) - m

        if len(now) < len(best) or best == []:
            best = now
            extra = e

        elif len(now) == len(best):
            if e < extra:
                best = now
                extra = e

print(len(best))
print(*best)