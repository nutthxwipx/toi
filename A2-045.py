import sys

def solve():
    lines = sys.stdin.read().splitlines()
    if not lines:
        return
    
    blocks = []
    for line in lines:
        line = line.strip()
        if line:
            blocks.append(line.split())
            
    n = len(blocks)
    results = []
    
    for i in range(n - 1, 0, -1):
        prev_block = blocks[i - 1]
        curr_block = blocks[i]
        
        calculated_hash = str(sum(int(x) for x in prev_block))
        provided_prev_hash = curr_block[0]
        
        if calculated_hash == provided_prev_hash:
            results.append(f"{i}P")
        else:
            results.append(f"{i}X")
            
    for res in results:
        print(res)

if __name__ == "__main__":
    solve()