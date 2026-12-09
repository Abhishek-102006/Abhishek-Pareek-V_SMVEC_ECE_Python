n = abs(int(input("Enter the Number:")))
a = n
Sum = 0
for i in range (n):
    digit = n%10
    Sum += digit
    n //=10

if (a % Sum == 0):
    print("The Given Number is Harshad Number")
else:
    print("The Given Number is not a Harshad Number")


#Harshad Number → if a number is divisible by the sum of its digits
