import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    p1 = [int(x) for x in input_data[1:1+n]]
    p2 = [int(x) for x in input_data[1+n:1+2*n]]
    
    p1.append(1)
    p2.append(1)
    
    matches = 0
    for i in range(n):
        u1, v1 = p1[i], p1[i+1]
        u2, v2 = p2[i], p2[i+1]
        
        if (u1 == u2 and v1 == v2) or (u1 == v2 and v1 == u2):
            matches += 1
            
    print(matches)

if __name__ == '__main__':
    solve()