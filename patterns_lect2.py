"""n = int(input())
for i in range(n):
    for j in range(i+1):
        print(j+1,end="")
    print()"""

n = int(input())
for i in range(n):
    for j in range(i+1):
        print(chr(65+i), end="")
    print()
# 65 means A 
    
