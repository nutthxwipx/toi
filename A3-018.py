import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    l = int(input_data[0])
    n = int(input_data[1])
    
    total_oranges = 0
    layers_sum = []
    
    for i in range(1, l + 1):
        oranges_in_layer = i * i
        total_oranges += oranges_in_layer
        layers_sum.append(total_oranges)
        
    remaining_oranges = total_oranges - n
    
    ans = 0
    for i in range(l):
        if remaining_oranges >= layers_sum[i]:
            ans = i + 1
            
    print(ans)

if __name__ == '__main__':
    solve()