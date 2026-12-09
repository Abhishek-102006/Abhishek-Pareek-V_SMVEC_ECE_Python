n = int(input())
mid = n//2

for i in range(n):
    for j in range(n):
        if ((0<i<n)):
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()
