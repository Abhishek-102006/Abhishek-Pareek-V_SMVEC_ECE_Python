print("Welcome to Price Calculator")

P = int(input("Enter the Price of the product:"))
Q = int(input("Enter the Quantity of the product:"))
D = 10

Total = P*Q
Discount = Total/D

print("Discount given by 10%")

Price = Total - Discount
print("The Price of the Product is: ", Price)
