import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    h1 = int(input_data[0])
    h2 = int(input_data[1])
    b1 = int(input_data[2])
    b2 = int(input_data[3])
    x = int(input_data[4])
    y = int(input_data[5])
    
    ans = 0
    for w_w in range(min(h1, b1) + 1):
        b_b = min(h2 - (h1 - w_w if h1 - w_w > 0 else 0), b2)
        b_b = max(0, min(b_b, h2))
        
        for w_b in range(min(h1 - w_w, b2 - b_b) + 1):
            b_w = min(h2 - b_b, b1 - w_w)
            
            same_color = w_w + b_b
            diff_color = w_b + b_w
            
            revenue = min(x, same_color) + min(y, diff_color)
            if revenue > ans:
                ans = revenue
                
    print(ans)

if __name__ == '__main__':
    solve()