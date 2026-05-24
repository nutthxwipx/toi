import sys

def solve():
    lines = sys.stdin.read().split()
    if not lines:
        return
    n = int(lines[0])
    k = int(lines[1])
    t = int(lines[2])
    
    visited = set()
    curr = 1
    count = 0
    
    while True:
        count += 1
        visited.add(curr)
        if curr == t:
            break
        
        next_person = (curr + k - 1) % n + 1
        if next_person == 1:
            break
        if next_person in visited:
            break
        curr = next_person
        
    print(count)

if __name__ == '__main__':
    solve()