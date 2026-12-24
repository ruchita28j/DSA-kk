# Q 1
"""n = int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end="")
    for j in range(i+1):
        print(j+1,end="")
    print()"""

# Q2
n = int(input())
for i in range(n):
    for j in range(n-i):
        print(n-i,end="")
    for j in range (i+1):
        print("",end="")
    print() 