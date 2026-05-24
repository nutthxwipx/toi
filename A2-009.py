n, c = map(int, input().split())

a = []

for i in range(n):
    a.append(list(map(int, input().split())))

team = []

for i in range(1, n + 1):
    if i == c:
        team.append([i, 1])
    else:
        team.append([i, 0])

while len(team) > 1:
    nxt = []

    for i in range(0, len(team), 2):
        t1, b1 = team[i]
        t2, b2 = team[i + 1]

        w = a[t1 - 1][t2 - 1]

        if w == t1:
            nxt.append([t1, b1])
        else:
            nxt.append([t2, b2])

        if w == t1 and t2 == c and b2 == 1:
            nxt[-1] = [t2, 0]

        if w == t2 and t1 == c and b1 == 1:
            nxt[-1] = [t1, 0]

    team = nxt

print(team[0][0])