import sys
import re

def solve():
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return
    t = int(input_data[0].strip())
    
    for i in range(1, t + 1):
        msg = input_data[i]
        words = re.findall(r'\b\w+\b', msg.lower())
        
        if "hello" in words or "hi" in words:
            print("Hello! How can I help you?")
        elif "bye" in words or "goodbye" in words:
            print("Goodbye! Have a nice day!")
        elif msg.endswith('?'):
            print("That's an interesting question!")
        elif any(char.isdigit() for char in msg):
            print("I see some numbers there!")
        elif len("".join(msg.split())) > 19:
            print("That's quite a long message!")
        else:
            print("I understand.")

if __name__ == "__main__":
    solve()