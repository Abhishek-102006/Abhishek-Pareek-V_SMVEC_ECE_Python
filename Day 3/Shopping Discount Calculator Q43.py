print("Shopping Discount Calculator")

amt = int(input("Enter the Amount:"))
a = (amt*5)//100
b = (amt*10)//100
c = (amt*20)//100

print("Your Final Discounted Amount")
print(("",(amt))[amt < 2000], end = "")
print(("", (amt - a))[2000<=amt<5000], end = "")
print(("", (amt - b))[5000<=amt<10000], end = "")
print(("", (amt - c))[amt>=10000], end = "")

