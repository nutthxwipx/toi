w, l, n = map(int, input().split())
p = int(input())

total_len = 2 * (w + l) * n
total_cost = total_len * p

print(total_len)
print(total_cost)