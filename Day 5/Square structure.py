n = int(input())      
for i in range(n):       # Outer LOOP
    for j in range(n):   # Inner LOOP
        print("*", end = " ")
    print()



n = int(input())
for i in range(n):
    for j in range(n):
        if ( i == 0 or i == n-1 or j == 0 or j == n-1):
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()


"""
NOTE:
Outer LOOP → Runs 1 time
Inner LOOP → Runs multiply times

Example:
Outer LOOP → i = 1
Inner LOOP → j = 1,2,3

Similarly
Outer LOOP → i = 2
Inner LOOP → j = 1,2,3

Similarly
Outer LOOP → i = 3
Inner LOOP → j = 1,2,3
"""
