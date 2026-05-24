def check(mid, n, k, a1, a2, b1, b2):
    count_c1_a = 0
    count_c1_b = 0
    for x in a1:
        if x <= mid:
            count_c1_a += 1
    for x in b1:
        if x <= mid:
            count_c1_b += 1
    c1 = min(count_c1_a, count_c1_b)
    
    count_c2_a = 0
    count_c2_b = 0
    for x in a2:
        if x <= mid:
            count_c2_a += 1
    for x in b2:
        if x <= mid:
            count_c2_b += 1
    c2 = min(count_c2_a, count_c2_b)
    
    if c1 + c2 < k:
        return False
        
    for x1 in range(c1 + 1):
        x2 = k - x1
        if 0 <= x2 <= c2:
            req_a1 = x1
            req_a2 = x2
            req_b1 = x1
            req_b2 = x2
            
            match_a = 0
            for i in range(n):
                can1 = 1 if a1[i] <= mid else 0
                can2 = 1 if a2[i] <= mid else 0
                if can1 and can2:
                    match_a += 1
                elif can1:
                    req_a1 = max(0, req_a1 - 1)
                elif can2:
                    req_a2 = max(0, req_a2 - 1)
            if req_a1 + req_a2 > match_a:
                continue
                
            match_b = 0
            for i in range(n):
                can1 = 1 if b1[i] <= mid else 0
                can2 = 1 if b2[i] <= mid else 0
                if can1 and can2:
                    match_b += 1
                elif can1:
                    req_b1 = max(0, req_b1 - 1)
                elif can2:
                    req_b2 = max(0, req_b2 - 1)
            if req_b1 + req_b2 > match_b:
                continue
                
            return True
            
    return False

n, k = map(int, input().split())
a1 = list(map(int, input().split()))
a2 = list(map(int, input().split()))
b1 = list(map(int, input().split()))
b2 = list(map(int, input().split()))

low = 1
high = 2000000
ans = high

while low <= high:
    mid = (low + high) // 2
    if check(mid, n, k, a1, a2, b1, b2):
        ans = mid
        high = mid - 1
    else:
        low = mid + 1

print(ans)