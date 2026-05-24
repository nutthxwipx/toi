import sys

def solve():
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return
        
    first_line = input_data[0].split()
    n = int(first_line[0])
    m = int(first_line[1])
    
    if not (1 <= n <= 10) or not (1 <= m <= 20):
        print("Data Incorrect")
        return
        
    total_score_all = 0
    team_outputs = []
    
    for i in range(1, n + 1):
        scores = list(map(int, input_data[i].split()))
        avg_score = sum(scores) / m
        max_score = max(scores)
        total_score_all += sum(scores)
        team_outputs.append(f"Team {i}: Average = {avg_score:.2f}, Max = {max_score}")
        
    for out in team_outputs:
        print(out)
    print(f"Total Score of All Teams = {total_score_all}")

if __name__ == "__main__":
    solve()