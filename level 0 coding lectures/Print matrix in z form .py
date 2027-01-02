arr = [[1,2,3,],[4,5,6],[7,8,9]]
row = len(arr)
col = len(arr[0])
for i in range(1):
    for j in range(col):
        print(arr[i][j],end=" ")
for i in range(1,2):
    for j in range(col):
        if arr[i]+[j] == 2:
            print(arr[i][j])