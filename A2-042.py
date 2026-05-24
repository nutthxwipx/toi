import sys

def solve():
    commands = []
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        commands.append(line)
        if line == "END":
            break
            
    stock = {}
    for cmd_str in commands:
        if cmd_str == "END":
            break
        parts = cmd_str.split()
        cmd = parts[0]
        
        if cmd == "ADD":
            name = parts[1]
            qty = int(parts[2])
            stock[name] = stock.get(name, 0) + qty
        elif cmd == "REMOVE":
            name = parts[1]
            qty = int(parts[2])
            current = stock.get(name, 0)
            if qty > current:
                print(f"Not enough stock for {name}")
                stock[name] = 0
            else:
                stock[name] = current - qty
            if stock[name] == 0:
                del stock[name]
        elif cmd == "CHECK":
            low_stock = [f"{k}: {v}" for k, v in stock.items() if v < 5]
            if low_stock:
                for item in low_stock:
                    print(item)
            else:
                print("All stocks are sufficient")
        elif cmd == "REPORT":
            for k, v in stock.items():
                print(f"{k}: {v}")

if __name__ == "__main__":
    solve()