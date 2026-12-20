'''Here I am writing the merge sorting algorithm using two functions merge and merge_sort'''
def merge(left, right):
    i=0
    j=0
    result=[]
    while i<len(left) and j<len(right):
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left_half=arr[:mid]
    right_half=arr[mid:]
    left_sorted=merge_sort(left_half)
    right_sorted=merge_sort(right_half)
    return merge(left_sorted, right_sorted)

assert merge_sort([8, 3, 5, 4]) == [3, 4, 5, 8]
assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert merge_sort([2, 2, 1, 1]) == [1, 1, 2, 2]
assert merge_sort([]) == []
assert merge_sort([-3, 0, -1]) == [-3, -1, 0]

print("All tests passed!")