n = 7
for i in range(n):       # rows 0 to 6
    for j in range(n):   # columns 0 to 6
        if (((j == 0 or j == 6) and i != 0) or (i == 0 and 0 < j < 6) or (i == 3)):
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()              # next line



"""
Note:
Two side pillars, a rounded top bar and a middle cross bar
"""
