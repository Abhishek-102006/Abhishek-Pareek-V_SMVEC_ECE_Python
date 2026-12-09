n = int(input("Enter the size (odd number >= 3 works best): "))
mid = n // 2

for i in range(n):
    for j in range(n):
        if (j == 0) or (i + j == n - 1 and i <= mid) or (i == j and i >= mid):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
