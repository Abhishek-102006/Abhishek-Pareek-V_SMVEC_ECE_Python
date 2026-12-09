name = input().split(" ")
a = len(name)

for i in range(a):
    now = name[i]
    print(now[::-1], end = " ")
