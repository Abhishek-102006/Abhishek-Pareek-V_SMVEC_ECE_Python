print("Prime Number or Not")
n = int(input("Enter the Number:"))
count = 0

for i in range(1,n+1,1):
    if(n%i == 0):
        count += 1

if (count == 2):
    print("The Given Number is a Prime Number")
else:
    print("The Given Number is not a Prime Number")


"""
n = int(input())
is_prime = True

if n < 2:
    is_prime = False
else:
    for i in range(2,n):
        if n%i == 0:
            is_prime = False

if is_prime:
    print("Prime")
else:
    print("Not Prime")
""" 
