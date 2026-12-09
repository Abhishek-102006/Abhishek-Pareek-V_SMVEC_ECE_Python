n = 7
for i in range(n):      
    for j in range(n):   
        if (j == 0 or (i == 0 or i == 3 or i == 6) and j < 6) or (j == 6 and i != 0 and i != 6 and i != 3):
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()


#((j == 0 or j == 6) and i != 0) or (i == 0 and 0 < j < 6) or (i == 3)
