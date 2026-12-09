print("Welcome to ABC Bank")

balance = 10000
deposit = int(input("Enter the Amount to be deposited:"))
balance += deposit
print("Amount Deposited Successfully!!")
print("Current Balance:", balance)

withdraw = int(input("Enter the Amount to be Withdraw:"))
balance -= withdraw
print("Amount Withdraw Successfully!!")
print("Current Balance:", balance)

fixed_deposit = int(input("Enter the Years of FD Applied:"))
balance *= fixed_deposit
print("After the", fixed_deposit, "years. Your FD Amount will be:", balance)

print("")
print("EMI Calculator")

P = int(input("Enter the Price of the Product:"))
N = int(input("Enter the Number of Installments [months]:"))
P //= N
print("Your Monthly Installments of the product for", N, "Months will be:", P)
