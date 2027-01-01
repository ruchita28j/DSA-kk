arr = [[1,2,3],[4,5,6],[7,8,9]]
row = len(arr)
col = len(arr[0])
for i in range(row):
    for j in range(col):
        if i == j:
            left_diagonal = arr[i][j]
            print(left_diagonal,end=" ")

print("\n")
for i in range(row):
    for j in range(col):
        if (i+j) == 2:
            right_diagonal = arr[i][j]
            print(right_diagonal,end=" ")

        
