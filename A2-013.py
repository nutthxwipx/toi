pearl_type, pearl_weight = input().split()
pearl_weight = int(pearl_weight)

tea_type, sweet_level, tea_volume = input().split()
sweet_level = int(sweet_level)
tea_volume = int(tea_volume)

pearl_energy = 0
if pearl_type == 'H':
    pearl_energy = 5 * pearl_weight
elif pearl_type == 'O':
    pearl_energy = 3 * pearl_weight
elif pearl_type == 'J':
    pearl_energy = 2 * pearl_weight

tea_energy_per_cc = 0
if tea_type == 'R':
    if sweet_level == 1:
        tea_energy_per_cc = 12
    elif sweet_level == 2:
        tea_energy_per_cc = 18
    elif sweet_level == 3:
        tea_energy_per_cc = 25
elif tea_type == 'T':
    if sweet_level == 1:
        tea_energy_per_cc = 15
    elif sweet_level == 2:
        tea_energy_per_cc = 20
    elif sweet_level == 3:
        tea_energy_per_cc = 30
elif tea_type == 'M':
    if sweet_level == 1:
        tea_energy_per_cc = 10
    elif sweet_level == 2:
        tea_energy_per_cc = 15
    elif sweet_level == 3:
        tea_energy_per_cc = 20

total_energy = pearl_energy + (tea_energy_per_cc * tea_volume)
print(total_energy)