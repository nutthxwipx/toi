import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    s = int(input_data[1])
    
    heights = [int(x) for x in input_data[2:2+n]]
    
    total_min_base = 0
    total_max_base = 0
    
    for h in heights:
        can1 = (h % 3 == 0)
        can2 = (h % 4 == 0)
        
        options = []
        if can1:
            h1 = h // 3
            options.append(2 * 4 * h1)
        if can2:
            h2 = h // 4
            options.append(2 * 3 * h2)
            
        total_min_base += min(options)
        total_max_base += max(options)
        
    print(total_min_base, total_max_base)

if __name__ == '__main__':
    solve()