import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    
    u = []
    v = []
    idx = 1
    for _ in range(n):
        curr_x = int(input_data[idx])
        curr_y = int(input_data[idx+1])
        u.append(curr_x + curr_y)
        v.append(curr_x - curr_y)
        idx += 2
        
    u.sort()
    v.sort()
    
    med_u = u[n // 2]
    med_v = v[n // 2]
    
    total_dist = 0
    for i in range(n):
        total_dist += abs(u[i] - med_u) + abs(v[i] - med_v)
        
    ans = total_dist / 2
    print(f"{ans:.1f}")

if __name__ == '__main__':
    solve()