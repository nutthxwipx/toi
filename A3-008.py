import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    k = int(input_data[1])
    c = [int(x) for x in input_data[2:2+n]]
    
    ans = 0
    freq = {}
    distinct = 0
    left = 0
    
    for right in range(n):
        color = c[right]
        if color not in freq or freq[color] == 0:
            freq[color] = 1
            distinct += 1
        else:
            freq[color] += 1
            
        while distinct >= k:
            ans += (n - right)
            left_color = c[left]
            freq[left_color] -= 1
            if freq[left_color] == 0:
                distinct -= 1
            left += 1
            
    print(ans)

if __name__ == '__main__':
    solve()