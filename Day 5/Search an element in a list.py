n = int(input("Enter the Number:"))
target = int(input("Enter the target number:"))

for i in range(n):
    if (i == target):
        break
        print("Targetted Number is found at")
    else:
        print("Number not found")
