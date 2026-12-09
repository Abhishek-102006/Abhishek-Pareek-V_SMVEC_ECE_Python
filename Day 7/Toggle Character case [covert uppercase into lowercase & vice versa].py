word = input()
ch = ""

for i in word:
    if i.islower():
        a = i.upper()
        ch += a

    else:
        b = i.lower()
        ch += b
print(ch)


"""
word = input()
result = ""

for ch in word:
    if 'a' <= ch <= 'z':
        result += chr(ord(ch) - 32)

    elif 'A' <= ch <= 'z':
        result += chr(ord(ch) + 32)

    else:
    result += ch
print(result)
"""
