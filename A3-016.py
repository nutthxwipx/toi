import sys
from collections import defaultdict, deque

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    m = int(input_data[1])
    
    adj = defaultdict(list)
    in_degree = [0] * m
    rule_target = [0] * m
    
    idx = 2
    for rule_id in range(m):
        k = int(input_data[idx])
        idx += 1
        for _ in range(k):
            src = int(input_data[idx])
            adj[src].append(rule_id)
            idx += 1
        target = int(input_data[idx])
        idx += 1
        
        in_degree[rule_id] = k
        rule_target[rule_id] = target
        
    queue = deque([1])
    lit_up = [False] * (n + 1)
    lit_up[1] = True
    
    while queue:
        curr = queue.popleft()
        for rule_id in adj[curr]:
            in_degree[rule_id] -= 1
            if in_degree[rule_id] == 0:
                t = rule_target[rule_id]
                if not lit_up[t]:
                    lit_up[t] = True
                    queue.append(t)
                    
    print(sum(lit_up))

if __name__ == '__main__':
    solve()