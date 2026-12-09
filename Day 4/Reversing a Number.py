"""
a = 578
b = str(a)

c = len(b)
for i in range(c-1, -1, -1):
    print(b[i], end="")


"""

n = int(input())
org = n
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //=10
print(reverse)

if (org == reverse):
    print("The Given Number is Palindrome")
else:
    print("The Given Number is not a Palindrome")
