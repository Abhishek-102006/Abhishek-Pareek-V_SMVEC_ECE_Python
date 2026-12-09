n = int(input())
mid = n//2

for i in range(n):
    for j in range(n):
        if((j == 0 and 0<=i<=n) or (0 <= j < n -1 and (i == 0 or i == mid)) or (0 < i < mid and j == n-1)):
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()
        
