import sys

def solve():
    name = sys.stdin.read().rstrip('\r\n')
    if not name:
        return
        
    first_char = name[0].upper()
    last_char = name[-1].upper()
    
    ascii_first = ord(first_char)
    ascii_last = ord(last_char)
    length = len(name)
    
    digits = []
    for i in range(1, 11):
        v = i - 1
        if i % 2 != 0:
            val = ascii_first + v
        else:
            val = ascii_last - v
            
        rem = val % length
        if rem > 9:
            rem = rem % 10
            
        digits.append(rem)
        
    selected_digits = digits[2:8]
    print(" ".join(map(str, selected_digits)))

if __name__ == "__main__":
    solve()