n, m = map(int, input().split())
red = [0] + list(map(int, input().split()))
blue = [0] + list(map(int, input().split()))

ans = 0
r_idx = 0
b_idx = 0

while r_idx < n or b_idx < m:
    r_start, r_end = red[r_idx], red[r_idx + 1] if r_idx < n else float('inf')
    b_start, b_end = blue[b_idx], blue[b_idx + 1] if b_idx < m else float('inf')
    
    if r_end == b_end and r_end != float('inf'):
        ans += 1
        r_idx += 1
        b_idx += 1
        continue

    if r_end < b_end:
        next_t = r_end
        r_next_idx = r_idx + 1
        b_next_idx = b_idx
    else:
        next_t = b_end
        r_next_idx = r_idx
        b_next_idx = b_idx + 1

    curr_t = max(r_start, b_start)

    r_y_start = 0 if r_idx % 2 == 0 else 1
    r_y_end = 1 if r_idx % 2 == 0 else 0
    b_y_start = 0 if b_idx % 2 == 0 else 1
    b_y_end = 1 if b_idx % 2 == 0 else 0

    if r_start < curr_t:
        r_y_curr = r_y_start + (r_y_end - r_y_start) * (curr_t - r_start) / (r_end - r_start)
    else:
        r_y_curr = r_y_start

    if b_start < curr_t:
        b_y_curr = b_y_start + (b_y_end - b_y_start) * (curr_t - b_start) / (b_end - b_start)
    else:
        b_y_curr = b_y_start

    if r_end < float('inf'):
        r_y_next = r_y_end
    else:
        r_y_next = r_y_curr

    if b_end < float('inf'):
        b_y_next = b_y_end
    else:
        b_y_next = b_y_curr

    if r_end > next_t:
        r_y_next = r_y_start + (r_y_end - r_y_start) * (next_t - r_start) / (r_end - r_start)
    if b_end > next_t:
        b_y_next = b_y_start + (b_y_end - b_y_start) * (next_t - b_start) / (b_end - b_start)

    diff_curr = r_y_curr - b_y_curr
    diff_next = r_y_next - b_y_next

    if diff_curr * diff_next < 0:
        ans += 1
    elif diff_curr == 0 and curr_t == 0:
        ans += 1

    r_idx = r_next_idx
    b_idx = b_next_idx

print(ans)