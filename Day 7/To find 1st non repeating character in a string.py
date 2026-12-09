"""
a = input("Enter a sentence:")
c = []
b = a.lower()
count = 0

for i in b:
    c.append(i)
print(c)


for j in c:
    if j in c:
        count += 1
print(count)

"""


word = input()
found = False
for ch in word:
    if word.count(ch) == 1:
        print(ch)
        found = True
        break
if not found:
    print("No Unique Character")
