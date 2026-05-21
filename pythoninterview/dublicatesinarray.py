arr = [4, 3, 2, 7,  2, 3, 1]

#this works for 0->n number in array onnly , when it is out of range we need nested loop

for i in range(len(arr)):
    index = abs(arr[i]) - 1

    if arr[index] < 0:
        print(abs(arr[i]))
    else:
        arr[index] = -arr[index]