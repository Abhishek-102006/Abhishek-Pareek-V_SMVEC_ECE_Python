a = int(input("Enter the 1st number:"))
num1 = bin(a)
print("Num1 in Binary:", num1)

b = int(input("Enter the 2nd number:"))
num2 = bin(b)
print("num2 in Binary:", num2)

print("Bitwise AND :" , a & b)
print("Bitwise OR :" , a | b)
print("Bitwise NOT:" , ~ a)
print("Bitwise XOR:" , a ^ b)
print("Bitwise Left Shift:", a << 2)
print("Bitwise Right Shift:", a >> 2)
