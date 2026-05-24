size, r_type = input().split()

price = 0
if size == 'S':
    if r_type == 'R': price = 60
    elif r_type == 'T': price = 80
elif size == 'M':
    if r_type == 'R': price = 80
    elif r_type == 'T': price = 100
elif size == 'L':
    if r_type == 'R': price = 100
    elif r_type == 'T': price = 120

top_input = input().split()
if top_input[0] != 'N':
    top_type = top_input[0]
    top_qty = int(top_input[1])
    
    if top_type == 'P':
        price += top_qty * 15
    elif top_type == 'E':
        price += top_qty * 10

print(price)