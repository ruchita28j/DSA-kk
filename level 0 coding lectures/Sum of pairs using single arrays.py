numbers = [1,2,3,4,5]
"""1+2 2+3 3+4 4+5 
   1+3 2+4 3+5
   1+4 2+5
   1+5 """
l = len(numbers)
for i in range(l):
    for j in range(i+1,l):
        total =numbers[i] + numbers[j] 
        print(numbers[i],"+",numbers[j],"=",total)