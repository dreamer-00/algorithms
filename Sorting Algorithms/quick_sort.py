def partition(arr):
    pivot=len(arr)-1
    i=-1
    j=0
    while j < pivot:
        if arr[j]<=arr[pivot]:
            i+=1
            arr[i], arr[j] = arr[j], arr[i]
        j+=1
    arr[i+1], arr[pivot] = arr[pivot], arr[i+1]
    return i+1


def partition_improved(arr):
    n=len(arr)
    mid=n//2
    pivot=n-1
    arr[mid], arr[pivot]=arr[pivot], arr[mid]
    i=-1
    j=0
    while j<pivot:
        if arr[j]<=arr[pivot]:
            i+=1
            arr[i], arr[j]=arr[j], arr[i]
        j+=1
    arr[i+1], arr[pivot]=arr[pivot], arr[i+1]
    return i+1


def quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivot_idx=partition_improved(arr)
    pivot=arr[pivot_idx]
    left=arr[:pivot_idx]
    right=arr[pivot_idx+1:]
    left_sorted=quick_sort(left)
    right_sorted=quick_sort(right)
    return left_sorted + [pivot] + right_sorted

#Tests
assert quick_sort([8, 4, 7, 2, 9, 5]) == [2, 4, 5, 7, 8, 9]
assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert quick_sort([3, 3, 1, 2, 2]) == [1, 2, 2, 3, 3]
assert quick_sort([-5, 3, -2, 0]) == [-5, -2, 0, 3]
assert quick_sort([]) == []

print("All tests passed!")