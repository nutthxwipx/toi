import re

s = input()
s_lower = s.lower()

matches = re.findall(r'bu+', s_lower)

if matches:
    max_u = max(len(m) - 1 for m in matches)
    print(f"Yes {max_u}")
else:
    b_idx = s_lower.find('b')
    if b_idx != -1:
        s_list = list(s)
        for i in range(b_idx + 1, min(b_idx + 6, len(s))):
            s_list[i] = 'U'
        print("".join(s_list))
    else:
        pattern = "BUU"
        res = (pattern * ((len(s) + 2) // 3))[:len(s)]
        print(res)