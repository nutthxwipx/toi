import sys
import math

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    
    if n == 1:
        print(0)
        return
        
    row_n = int(math.ceil(math.sqrt(n)))
    print(row_n - 1)

if __name__ == '__main__':
    solve()