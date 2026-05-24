import sys

def solve():
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return
    n = int(input_data[0].strip())
    grid = list(map(int, input_data[1].split()))
    commands = input_data[2].strip()
    
    pos = grid.index(1)
    treasure = grid.index(2)
    
    for cmd in commands:
        if cmd == 'L':
            next_pos = pos - 1
        elif cmd == 'R':
            next_pos = pos + 1
        else:
            continue
            
        if 0 <= next_pos < n:
            if next_pos == treasure:
                grid[pos] = 0
                pos = next_pos
                grid[pos] = 1
                break
            else:
                grid[pos] = 0
                pos = next_pos
                grid[pos] = 1
                
    print(*(grid))

if __name__ == "__main__":
    solve()