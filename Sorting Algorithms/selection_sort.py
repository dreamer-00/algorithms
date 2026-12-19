'''Here I am writing a function which takes an array and gives the sorted array as output'''

def selection_sort(arr):
    n=len(arr)
    for i in range(n-1):
        min_idx=i
        for j in range(i+1, n):
            if arr[j]<arr[min_idx]:
                min_idx=j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
#Tests
print(selection_sort([7, 3, 5, 2, 9, 1]))
print(selection_sort([5, 4, 3, 2, 1]))
print(selection_sort([1, 2, 3, 4, 5]))
print(selection_sort([-4, 7, -2, 0, 3]))