word = input()
count = 0
num = 0
special = 0
space = 0

for i in word:
    if i.isalpha():
        count += 1
    elif i.isdigit():
        num += 1
    elif i == " ":
        space += 1
    else:
        special += 1
print("Aplhabets:", count)
print("Digits:", num)
print("Special Characters:", special)
print("Spaces:", space)
        
