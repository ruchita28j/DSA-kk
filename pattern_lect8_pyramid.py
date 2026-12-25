# Half pyramid 
"""n = int(input())
for i in range(n+1):
    for j in range(i):
        print("*",end="")
    print()"""

# Inverted Half Pyramid 
"""n = int(input())
for i in range(n):
    for j in range(n-i):
        print("*",end="")
    print()"""

# Full pyramid 
"""n = int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end="")
    for j in range(i):
        print(" *",end="")
    print()"""

# Inverted Full pyramid
"""n = int(input())
for i in range(n):
    for j in range(i):
        print(" ",end="")
    for j in range(n-i):
        print(" *",end="")
    print()""" 

# Hollow half pyramid 
"""n = int(input())
for i in range(n):
    for j in range(n-i):
        if i == 0 or j ==0 or j == n - i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()"""

#Hollow full pyramid
n = int(input())
for i in range(n):
    for j in range(n-i-1):             # leading spaces
        print(" ", end="")
    for j in range(i+1):
        if j == 0 or j == i or i == n-1:   # left, right, bottom wall
            print("* ", end="")
        else:
            print("  ", end="")        # 2 spaces, same width as "* "
    print()