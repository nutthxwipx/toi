import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    hours = [int(x) for x in input_data[1:1+n]]
    
    hours.sort()
    
    heavy_jobs = [x for x in hours if x > 18]
    light_jobs = [x for x in hours if x <= 18]
    
    days = 0
    while heavy_jobs:
        heavy_jobs.pop()
        days += 1
        if light_jobs:
            light_jobs.pop()
        else:
            days += 1
            
    days += len(light_jobs)
    print(days)

if __name__ == '__main__':
    solve()import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    lengths = [int(x) for x in input_data[1:1+n]]
    
    lengths.sort()
    
    total_distance = 0
    current_prefix_sum = 0
    
    for length in lengths:
        current_prefix_sum += length
        total_distance += current_prefix_sum * 2
        
    print(total_distance)

if __name__ == '__main__':
    solve()