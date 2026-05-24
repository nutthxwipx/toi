import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    m = int(input_data[1])
    
    intervals = []
    idx = 2
    for _ in range(m):
        s = int(input_data[idx])
        t = int(input_data[idx+1])
        intervals.append((s, t))
        idx += 2
        
    intervals.sort(key=lambda x: x[1])
    
    count = 0
    last_end = -1
    for s, t in intervals:
        if s > last_end:
            count += 1
            last_end = t
            
    print(count)

if __name__ == '__main__':
    solve()