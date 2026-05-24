import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    x = [int(i) for i in input_data[1:1+n]]
    x.sort(reverse=True)
    
    total_energy = 0
    drone_count = 0
    
    for idx, dist in enumerate(x):
        drone_id = (idx // 10) + 1
        is_last_trip = (idx % 10 == 9) or (idx == n - 1)
        
        if is_last_trip:
            total_energy += drone_id * dist
        else:
            total_energy += drone_id * dist * 2
            
    print(total_energy)

if __name__ == '__main__':
    solve()