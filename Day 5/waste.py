n = int(input("Enter the Number:"))
target = int(input("Enter the target number:"))

for i in range(n):
    if (i == target):
        print("Targetted Number is found at", n[i])
        break
    else:
        print("Number not found")
