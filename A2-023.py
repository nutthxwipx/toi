import re

s = input().strip()
s_lower = s.lower()

is_valid = True
for char in s_lower:
    if char not in 'rabit':
        is_valid = False
        break

if not is_valid:
    for idx, char in enumerate(s_lower):
        if char not in 'rabit':
            print(f"no {idx}")
            break
else:
    has_r_or_b = ('r' in s_lower) or ('b' in s_lower)
    has_only_it = all(char in 'it' for char in s_lower)
    
    if has_only_it and not has_r_or_b:
        print(f"unknown {len(s)}")
    else:
        is_pure = True
        wrong_idx = -1
        
        for idx, char in enumerate(s_lower):
            if char == 'r':
                if idx + 1 >= len(s_lower) or s_lower[idx + 1] != 'a':
                    is_pure = False
                    wrong_idx = idx + 1
                    break
            elif char == 'a':
                if idx == 0 or s_lower[idx - 1] not in 'ra':
                    is_pure = False
                    wrong_idx = idx
                    break
            elif char == 'b':
                if idx + 1 >= len(s_lower) or s_lower[idx + 1] not in 'it':
                    is_pure = False
                    wrong_idx = idx + 1
                    break
                    
        if is_pure:
            a_matches = re.findall(r'a+', s_lower)
            max_a = max(len(match) for match in a_matches) if a_matches else 0
            print(f"yes {max_a}")
        else:
            print(f"no {wrong_idx}")