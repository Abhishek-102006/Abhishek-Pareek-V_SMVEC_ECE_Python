n = int(input("Enter the Number:"))
total = 0

for i in range(1,n):
    if(n%i == 0):
        total += i

if (total == n):
    print("The Given Number is Perfect Number")
else:
    print("The Given Number is not a Perfect Number")
