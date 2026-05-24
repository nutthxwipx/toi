import sys

def solve():
    line = sys.stdin.read().strip()
    if not line:
        return
    parts = list(map(int, line.split()))
    a = parts[0]
    b = parts[1]
    d = parts[2]
    r = parts[3]
    
    count = 0
    for x in range(a, b + 1):
        if x % d == r:
            count += 1
            
    print(count)

if __name__ == "__main__":
    solve()