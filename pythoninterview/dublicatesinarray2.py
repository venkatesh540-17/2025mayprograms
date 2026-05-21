arr = [4, 3, 2, 7,  2, 3, 1]
for i in range(len(arr)):
    isdublicate=False
    for j in range(i):
        if arr[i]==arr[j]:
            isdublicate=True
            break
    if isdublicate:
        print(arr[i])
