import time
time1 = time.time_ns()
Arr = [64,34,25,12,22,11,90]

def bubblesort(Arr):
    n = len(Arr)
    for i in range(n):
        swapped = False
        for j in range (0,n-i-1):
            if Arr[j] > Arr[j+1]:
                Arr[j], Arr[j+1] = Arr[j+1], Arr[j]
                swapped = True
        if swapped == False:
            break

a = bubblesort(Arr)
print(Arr)

time2 = time.time_ns()
arr2 = [90, 80, 70, 60, 50, 40]
#############################################################
def bubblesort2(Arr):
    swapped = True
    while swapped:
        swapped = False
        for i in range(len(Arr) - 1):
            if Arr[i] > Arr[i + 1]:
                swapped = True
                temp = Arr[i + 1]
                Arr[i + 1] = Arr[i]
                Arr[i] = temp
    return Arr


bubblesort2(arr2)
print(arr2)


print(time2 - time1)
