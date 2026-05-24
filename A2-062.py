import sys

def solve():
    line = sys.stdin.read().strip()
    if not line:
        return
    parts = line.split()
    s = int(parts[0])
    e = int(parts[1])
    
    primes = []
    for num in range(s, e + 1):
        if num < 2:
            continue
        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
            
    if primes:
        print(" ".join(map(str, primes)))
    print(f"Total primes: {len(primes)}")

if __name__ == "__main__":
    solve()