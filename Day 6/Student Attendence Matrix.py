"""
Student Attendence Matrix: Store Attendence for N students across M days. Display the attendence information using nested loops
"""

n = int(input())
m = int(input())

for i in range (n):
    for j in range(m):
        attendence = int(input())
        print(attendence, end = "")
    print()
