#Q there is only one pattern in lect 7
n = int(input())
for i in range(n):
    for j in range(i):
        print(" ",end="")
    for j in range(n+1):
        print("*",end="")
    print()