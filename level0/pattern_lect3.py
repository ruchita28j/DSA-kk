"""n = int(input())
for i in range(n):
    for j in range(i+1):
        print(chr(65+i+j), end="")
    print()"""
#chr has one job here: turn the number into a letter.

n = int(input())
for i in range(n):
    for j in range(i+1):
        print(chr (69-i+j), end="")
    print()