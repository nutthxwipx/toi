import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    lengths = [int(x) for x in input_data[1:1+n]]
    
    lengths.sort()
    
    total_distance = 0
    current_prefix_sum = 0
    
    for length in lengths:
        current_prefix_sum += length
        total_distance += current_prefix_sum * 2
        
    print(total_distance)

if __name__ == '__main__':
    solve()