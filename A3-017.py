import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    w = int(input_data[0])
    l = int(input_data[1])
    m = int(input_data[2])
    not_n = int(input_data[3])
    
    min_waste = float('inf')
    
    for a in range(m, not_n + 1):
        rem_l = l % a
        rem_w = w % a
        waste = (w * rem_l) + (rem_w * (l - rem_l))
        if waste < min_waste:
            min_waste = waste
            
    print(min_waste)

if __name__ == '__main__':
    solve()