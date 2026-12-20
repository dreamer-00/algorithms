'''Here the problem asks us to write a funciton to sort an array in ascending order using no built in funcitons and in O(nlogn) time complexity'''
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

#Tests
assert merge_sort([5,2,3,1]) == [1,2,3,5]
assert merge_sort([5,1,1,2,0,0]) == [0,0,1,1,2,5]
print("All test cases passed!!")