n = int(input("Enter the Number:"))
b = n
a = []
count = 0
for i in range(1,n+1):
    if(n%i == 0):
        
        count += 1

        if (count == 2):
            a.append(i)
            print(a)
