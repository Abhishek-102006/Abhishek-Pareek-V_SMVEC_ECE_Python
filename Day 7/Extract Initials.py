name = input().split(" ")
a = len(name)
c = []
 
for i in range(a):
    now = name[i]
    c.append(now[0])
print("initial:", (".".join(c)).upper())
    
