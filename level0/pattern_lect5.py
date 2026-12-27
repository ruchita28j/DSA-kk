# Q 1
"""n = int(input())
for i in range(n):
    for j in range(1,n-i):
        print(".",end="")
    for j in range(i+1,2*i+2):
        print(j,end="")
    for j in range(2*i,i,-1):
        print(j,end="")
    print()"""

#Q2
n = int(input())
for i in range(n):
    for j in range(1,n-i):
        print(" ",end="")
    for j in range(2*i+1):
        print("*",end="")
    print()

   



