arr_1 = [1,2,3,4]
arr_2 = [5,6,7,8]
for i in range(len(arr_1)):
    for j in range(len(arr_2)):
        total = arr_1[i] + arr_2[j]
        print(arr_1[i],"+",arr_2[j],"=",total)

