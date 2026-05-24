import sys

def solve():
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return
    
    first_line = input_data[0].split()
    n = int(first_line[0])
    d = int(first_line[1])
    
    hashtag_names = {
        1: "TechTrends",
        2: "EcoLife",
        3: "FoodieHeaven",
        4: "FashionWeek",
        5: "HealthyLiving"
    }
    
    results = []
    top_performer = ""
    max_total = -1
    
    for i in range(1, n + 1):
        parts = list(map(int, input_data[i].split()))
        hid = parts[0]
        usages = parts[1:]
        
        total = sum(usages)
        avg = total / d
        
        if usages[-1] > usages[0]:
            trend = "GROWING"
        elif usages[-1] < usages[0]:
            trend = "DECLINING"
        else:
            trend = "STABLE"
            
        name = hashtag_names[hid]
        results.append(f"{name}: {total} total, {avg:.2f} avg, {trend}")
        
        if total > max_total:
            max_total = total
            top_performer = name
            
    for res in results:
        print(res)
    print(f"Top performer: {top_performer}")

if __name__ == "__main__":
    solve()