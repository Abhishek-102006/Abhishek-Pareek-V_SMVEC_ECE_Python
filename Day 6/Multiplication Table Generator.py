"""
Multiplication Table Generator: Generate multiplication tables from 1 to N, displaying each table up to M muliples.
"""

a = int(input())    # which table
b = int(input())    # no. of times

for i in range(1, a+1):
    print("Table:", i)
    
    for j in range(1, b+1):
        print(i, "x", j, "=", i*j)

    print()
