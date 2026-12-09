n = int(input("Enter a number:"))
b = []

for i in range(1,n+1):
    if (n % i == 0):
        b.append(i)
m = len(b)
for j in range(m-1,-1,-1):
    print(b[j])
