import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    l = int(input_data[1])
    
    h = [int(x) for x in input_data[2:2+n]]
    a = [int(x) for x in input_data[2+n:2+n+l]]
    
    max_prefix = [0] * n
    curr_max = 0
    for i in range(n):
        if h[i] > curr_max:
            curr_max = h[i]
        max_prefix[i] = curr_max
        
    for pos in a:
        idx = pos - 1
        if idx == 0:
            print(1)
        else:
            required_height = max_prefix[idx - 1] + 1
            chair = required_height - h[idx]
            print(max(0, chair))

if __name__ == '__main__':
    solve()