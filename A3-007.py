import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    l = int(input_data[0])
    n = int(input_data[1])
    
    low = 1
    high = 200000
    band_idx = 1
    
    while low <= high:
        mid = (low + high) // 2
        total_cells_before = 0
        for b in range(1, mid):
            h_b = l
            w_b = l
            cells_in_band = h_b * w_b
            total_cells_before += cells_in_band
            
        if total_cells_before < n:
            band_idx = mid
            low = mid + 1
        else:
            high = mid - 1
            
    print(band_idx)

if __name__ == '__main__':
    solve()