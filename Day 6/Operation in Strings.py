"""
Operation in Strings
"""

a = "Hi, I am Harsh, learning python programming language"
print(a.title())
print(a.strip())
print(a.split(   ))

#Join
aaa = ["Python","is","easy"]
print("*".join(aaa), "\n")


#replace
b = "Java is easy"
b = b.replace("Java","Python")
print(b)


#Find
c = "programming"
print(c.find("g"))
print(c.find("z"))


#index
print(c.index("i"))
#print(c.index("z"))   #Value Error


#Count
print(c.count("g"))
print(c.count("rg"))


#Startswith & Endswith
email  = "Student@gmail.com"
print(email.startswith("Student"))
print(email.endswith("com"))



#isalpha & isdigit
a1 = "python123"
a2 = "python"
a3 = 1234
print(a1.isalpha())
print(a2.isalpha())
print(a3.isdigit())





















