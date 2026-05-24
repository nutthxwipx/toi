import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    k = int(input_data[1])
    
    s = [int(x) for x in input_data[2:2+n]]
    
    winner_time = min(s)
    total_winner_time = winner_time * k
    
    not_eliminated = 0
    for time_per_round in s:
        winner_laps = total_winner_time // time_per_round
        if winner_laps >= k - 1:
            not_eliminated += 1
            
    print(not_eliminated)

if __name__ == '__main__':
    solve()