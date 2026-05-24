fname = input()
lname = input()
age = int(input())

if len(fname) > 5 and len(lname) > 5:
    password = fname[:2] + lname[-1] + str(age % 10)
else:
    password = fname[0] + str(age) + lname[-1]

print(password)