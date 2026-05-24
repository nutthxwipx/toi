import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    k = int(input_data[1])
    arr = [int(x) for x in input_data[2:2+n]]
    
    counts = [0] * (k + 1)
    pods_filled = 0
    
    for x in arr:
        counts[x] += 1
        min_in_all = min(counts[1:k+1])
        if min_in_all > pods_filled:
            pods_filled = min_in_all
            
    total_remaining = n - (pods_filled * k)
    print(total_remaining)

if __name__ == '__main__':
    solve()