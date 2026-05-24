import sys

def solve():
    line = sys.stdin.read().strip()
    if not line:
        return
    parts = line.split()
    r = int(parts[0])
    x = int(parts[1])
    y = int(parts[2])
    
    lhs = x**2 + y**2
    rhs = r**2
    
    if lhs < rhs:
        print("IN")
    elif lhs == rhs:
        print("ON")
    else:
        print("OUT")

if __name__ == "__main__":
    solve()