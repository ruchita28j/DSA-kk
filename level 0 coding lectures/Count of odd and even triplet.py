arr = [2,3,4,5,6,7]
l = len(arr)
count_even = 0
count_odd = 0
for i in range(l):
    for j in range(i+1,l):
        for k in range(j+1,l):
            sum = arr[i]+arr[j]+arr[k]
            print(arr[i],"+",arr[j],"+",arr[k],"=",sum)
            if sum % 2 == 0:
                count_even += 1
            else:
                count_odd += 1
print(count_even," ",count_odd)

