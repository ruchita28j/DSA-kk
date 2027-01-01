""" arr = [[1,2,3],[4,5,6],[7,8,9]]
   0 1 2
0  1 2 3
1  4 5 6
2  7 8 9 """ 
arr = [[1,2,3],[4,5,6],[7,8,9]] 
row = len(arr)
col = len(arr[0])
for i in range (row):
    for j in range(col):
     print(arr[i][j],end=" ")
    print("\n")