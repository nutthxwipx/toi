R, C = map(int, input().split())
curr_r, curr_c = map(int, input().split())
n = int(input())

grid = [[0] * C for _ in range(R)]

for _ in range(n):
    inf_r, inf_c = map(int, input().split())
    for r in range(max(0, inf_r - 2), min(R, inf_r + 3)):
        for c in range(max(0, inf_c - 2), min(C, inf_c + 3)):
            dist = max(abs(r - inf_r), abs(c - inf_c))
            if dist == 0:
                grid[r][c] = max(grid[r][c], 100)
            elif dist == 1:
                grid[r][c] = max(grid[r][c], 60)
            elif dist == 2:
                grid[r][c] = max(grid[r][c], 20)

safe_count = 0
for r in range(R):
    for c in range(C):
        if grid[r][c] == 0:
            safe_count += 1

print(safe_count)
print(f"{grid[curr_r][curr_c]}%")