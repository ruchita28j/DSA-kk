arr = [1,2,2,3,3,4,5,5]
n = len(arr)
vis = [False] * n

for i in range(n):
    if not vis[i]:
        count = 1
        for j in range(i+1, n):
            if arr[i] == arr[j]:
                count += 1
                vis[j] = True
        print(arr[i], "->", count)
