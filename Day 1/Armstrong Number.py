a = input("Enter a value:")
f = int(a)
b = len(a)
c = []
for i in range(0,b):
    d = int(a[i])
    e = d**b
    c.append(e)
add = sum(c)
print(add)
if add == f:
    print("The Given number is a Amrstrong Number")
else:
    print("The Given number is not a Amrstrong Number")


"""
number = int(input("Enter a number") 
digits = len(str(number))

total = 0

while number > 0:
    digit = number %10
    total += digit ** digits
    number //= 10

if total == original:
    print("Armstrong Number")
else:
    print("Not a Armstrong Number")
"""
