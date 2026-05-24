import sys

def solve():
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return
    n = int(input_data[0].strip())
    
    if n == 0:
        print("Student:")
        print("Highest score: 0")
        print("Lowest score: 0")
        print("Average score: 0.0")
        print("Students who scored above average:")
        return
        
    scores = list(map(int, input_data[1].split()))
    
    student_names = [f"Student{i}" for i in range(1, n + 1)]
    print(f"Student: {' '.join(student_names)}")
    
    highest = max(scores)
    lowest = min(scores)
    average = sum(scores) / n
    
    print(f"Highest score: {highest}")
    print(f"Lowest score: {lowest}")
    print(f"Average score: {average:.1f}")
    print("Students who scored above average:")
    
    for i in range(n):
        if scores[i] > average:
            print(f"Student {i + 1}")

if __name__ == "__main__":
    solve()