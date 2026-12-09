print("Academic Grade Calcultor")

mark = int(input("Enter your Marks (0 - 100): "))
pass_mark = int(input("Enter pass mark:"))

print("Passed:", mark >= pass_mark)
print("Distinction:", mark >= 75)
print("Failed:", mark < pass_mark)
print("Exactly 75:", mark == 75)
print("Not 100:", mark != 100)
