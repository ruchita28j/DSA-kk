arr = [1,2,2,3,4,4,5,6]
n = len(arr)
vis = [False for i in range(n)]
count = 0
for i in range(n):
    if vis[arr[i]] == False:
        count += 1
        vis[arr[i]] = True
print(count)

"""Visited array: quick note

vis starts all False, but it changes inside the loop, and those changes stay for the next iterations.

Every step is check → count → mark:

python
if vis[x] == False:   # check: have I seen x?
    count += 1        # count: it's new
    vis[x] = True     # mark: remember it
= assigns (changes the value)
== compares (changes nothing)
Skip the mark and everything looks new every time
vis[x] works only if 0 <= x < len(vis); otherwise use a set"""