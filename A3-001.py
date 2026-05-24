import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    
    adj = {}
    weights = {}
    
    idx = 1
    for i in range(1, n + 1):
        w = int(input_data[idx])
        left = int(input_data[idx+1])
        right = int(input_data[idx+2])
        adj[i] = (left, right)
        weights[i] = w
        idx += 3
        
    def get_min_add(curr):
        if curr not in adj:
            return 0, weights.get(curr, 0)
            
        left_child, right_child = adj[curr]
        
        left_added, left_w = get_min_add(left_child)
        right_added, right_w = get_min_add(right_child)
        
        target = max(left_w, right_w)
        added_here = (target - left_w) + (target - right_w)
        
        return left_added + right_added + added_here, target * 2
        
    ans, _ = get_min_add(1)
    print(ans)

if __name__ == '__main__':
    solve()