import sys

def solve():
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return
    n = int(input_data[0].strip())
    
    shots = []
    for i in range(1, n + 1):
        parts = list(map(int, input_data[i].split()))
        shots.append((parts[0], parts[1], parts[2]))
        
    for tx in range(0, 1001):
        for ty in range(0, 1001):
            valid = True
            for x, y, d in shots:
                if (tx - x)**2 + (ty - y)**2 != d**2:
                    valid = False
                    break
            if valid:
                print(f"{tx} {ty}")
                return

if __name__ == "__main__":
    solve()