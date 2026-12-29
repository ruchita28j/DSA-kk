arr = [2,3,4,5,6,7]
l = len(arr)
for i in range(l):
    for j in range(i+1,l):
        for k in range(j+1,l):
            sum = arr[i]+arr[j]+arr[k]
            print(arr[i],"+",arr[j],"+",arr[k],"=",sum)
