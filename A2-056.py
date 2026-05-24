import sys

def solve():
    input_data = sys.stdin.read().splitlines()
    if len(input_data) < 2:
        return
    
    codes = list(map(int, input_data[1].split()))
    
    counts = {}
    for c in codes:
        counts[c] = counts.get(c, 0) + 1
        
    rare_codes = [c for c, count in counts.items() if count == 1]
    rare_codes.sort()
    
    if rare_codes:
        print(" ".join(map(str, rare_codes)))
    else:
        print()

if __name__ == "__main__":
    solve()