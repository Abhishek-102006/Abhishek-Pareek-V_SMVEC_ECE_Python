a = int(input("Enter a Number:"))
while a>0:
    b = a%2
    print(b, end="")
    a //=2
    
//
number = int(input("Enter the value:"))
if number == 0:
    print("Binary = 0")
else:
    binary = ""
    while number > 0:
        remainder = number % 2
        binary = str(remainder) + binary
        number //=2
    print("Binary=", binary)
