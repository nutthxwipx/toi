import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    s = int(input_data[1])
    
    forward = [0] * (n + 1)
    for i in range(1, n + 1):
        forward[i] = int(input_data[1 + i])
        
    visited = set()
    curr = s
    while curr != 0 and curr not in visited:
        visited.add(curr)
        curr = forward[curr]
        
    print(len(visited))

if __name__ == '__main__':
    solve()