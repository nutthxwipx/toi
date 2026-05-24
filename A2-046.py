import sys

def solve():
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return
    t = int(input_data[0].strip())
    vowels_set = set("aeiouAEIOU")
    
    for i in range(1, t + 1):
        line = input_data[i]
        total_vowels = 0
        max_consecutive = 0
        current_consecutive = 0
        
        for char in line:
            if char in vowels_set:
                total_vowels += 1
                current_consecutive += 1
                if current_consecutive > max_consecutive:
                    max_consecutive = current_consecutive
            else:
                current_consecutive = 0
                
        print(f"Line {i}: vowels = {total_vowels}, max_consecutive = {max_consecutive}")

if __name__ == "__main__":
    solve()