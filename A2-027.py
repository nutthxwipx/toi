n = int(input())
scores = []

for _ in range(n):
    scores.append(int(input()))

max_score = max(scores)
top_count = scores.count(max_score)

print(max_score)
print(top_count)