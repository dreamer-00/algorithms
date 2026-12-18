'''Here I am writing a function to count occurences of an element in an array using Bin Search'''

def lower_bound(arr, target):
    left=0
    right=len(arr)-1
    answer=len(arr)
    while left<=right:
        mid=(left+right)//2
        if arr[mid]>=target:
            answer=mid
            right=mid-1
        else:
            left=mid+1
    return answer
def upper_bound(arr, target):
    left=0
    right=len(arr)-1
    answer=len(arr)
    while left<=right:
        mid=(left+right)//2
        if arr[mid]>target:
            answer=mid
            right=mid-1
        else:
            left=mid+1
    return answer

#Tests
print(lower_bound([1,2,2,2,4,5], 2))
print(lower_bound([1,3,5,7], 4))
print(lower_bound([2,4,6,8], 1))
print(lower_bound([2,4,6,8], 10))
print(upper_bound([1,2,2,2,4,5], 2))
print(upper_bound([1,3,5,7], 4))
print(upper_bound([2,4,6,8], 1))
print(upper_bound([2,4,6,8], 10))

def count_occ(arr, target):
    return upper_bound(arr, target) - lower_bound(arr, target)
