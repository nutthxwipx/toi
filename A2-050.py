import sys

def solve():
    line = sys.stdin.read().strip()
    if not line:
        return
    parts = line.split()
    x = int(parts[0])
    k = parts[1].upper()
    
    if not (3 <= x <= 99):
        return
        
    mid = (x - 1) / 2
    
    for r in range(x):
        row_chars = []
        for c in range(x):
            is_diag1 = (r + c == int(mid)) or (r + c == x - 1 + int(mid))
            is_diag2 = (r - c == int(mid)) or (c - r == int(mid + 0.5))
            
            if x % 2 == 0:
                mid1 = (x - 2) // 2
                mid2 = x // 2
                is_diag1 = (r + c == mid1) or (r + c == mid2) or (r + c == x - 1 + mid1) or (r + c == x - 1 + mid2)
                is_diag2 = (r - c == mid1) or (r - c == mid2) or (c - r == mid1) or (c - r == mid2)
                
            if is_diag1 or is_diag2:
                if k == '#':
                    row_chars.append('#')
                else:
                    if x % 2 != 0:
                        dist = int(abs(r - mid) + abs(c - mid)) // 2
                    else:
                        mid1 = (x - 2) // 2
                        mid2 = x // 2
                        dr = min(abs(r - mid1), abs(r - mid2))
                        dc = min(abs(c - mid1), abs(c - mid2))
                        dist = dr + dc
                        
                    curr_ord = ord(k) + dist
                    if curr_ord <= ord('Z'):
                        row_chars.append(chr(curr_ord))
                    else:
                        overflow = curr_ord - ord('Z')
                        row_chars.append(chr(ord('Z') - overflow))
            else:
                row_chars.append('-')
        print("".join(row_chars))

if __name__ == "__main__":
    solve()