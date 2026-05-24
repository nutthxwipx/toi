import sys

def solve():
    lines = sys.stdin.read().splitlines()
    if len(lines) < 6:
        return
        
    matrix_a = []
    for i in range(3):
        matrix_a.append(list(map(int, lines[i].split())))
        
    matrix_b = []
    for i in range(3, 6):
        matrix_b.append(list(map(int, lines[i].split())))
        
    mod_val = 2**15 + 9
    matrix_c = [[0]*3 for _ in range(3)]
    
    for i in range(3):
        for j in range(3):
            total = 0
            for k in range(3):
                total += matrix_a[i][k] * matrix_b[k][j]
            matrix_c[i][j] = total % mod_val
            
    for row in matrix_c:
        print(*(row))

if __name__ == "__main__":
    solve()