c = input().split(" ")

largest = 0
large = ""

for i in c:
    if len(i) > largest:
        largest = len(i)
        large = i

print(large)

