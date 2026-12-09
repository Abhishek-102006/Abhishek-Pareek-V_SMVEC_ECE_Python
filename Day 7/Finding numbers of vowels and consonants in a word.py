a = input("Enter an String:")
b = len(a)
count = 0

for i in a:
    if i in "aeiouAEIOU":
        count += 1

print("The Total Vowels in the string is:", count)
print("The Total Consonants in the string is:", b - count)
