n = int(input())
for i in range(n):
    if i % 1 == 0 and i % i:
        print(i,"is a prime number")
    else:
        print(i,"is not a prime number")