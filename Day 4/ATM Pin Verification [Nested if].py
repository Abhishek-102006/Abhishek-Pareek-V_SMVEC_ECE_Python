print("ATM PIN Verification")

a = 1234
x = int(input("Enter your 4 Digit ATM PIN:"))
b = str(x)

if (len(b) == 4):
    if(x == a):
        print("Access Granted")
    else:
        print("Incorrect PIN")
else:
    print("Invalid PIN Format")
    
