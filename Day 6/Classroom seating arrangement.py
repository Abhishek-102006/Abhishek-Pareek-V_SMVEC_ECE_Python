"""
Classroom seating arrangement: A Classroom has R rows and C columns. Display the seat numbers in a grid format
"""


r = int(input("Enter the number of rows:"))
c = int(input("Enter the number of columns:"))

seat = 1

for i in range(r):     # Numbers of lines printing
    for j in range(c):  # Acting like a column
        print(seat, end = " ")
        seat += 1
    print()
