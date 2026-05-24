mouth = int(input())
day = int(input())

if mouth == 1 or mouth == 2:
    print("winter")

elif mouth == 3:
    if day >= 21:
        print("spring")
    else:
        print("winter")

elif mouth == 4 or mouth == 5:
    print("spring")

elif mouth == 6:
    if day >= 21:
        print("summer")
    else:
        print("spring")

elif mouth == 7 or mouth == 8:
    print("summer")

elif mouth == 9:
    if day >= 21:
        print("fall")
    else:
        print("summer")

elif mouth == 10 or mouth == 11:
    print("fall")

elif mouth == 12:
    if day >=21:
        print("winter")
    else:
        print("fall")