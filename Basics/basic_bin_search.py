'''Here I am writing a function for basic binary search operation'''

def binary_search(arr, target):
    left=0
    right=len(arr)-1
    while left<=right:
        mid=(left+right)//2
        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            left=mid+1
        elif arr[mid]>target:
            right=mid-1
    return -1
print(binary_search([1, 3, 5, 7, 9], 7))
print(binary_search([2, 4, 6, 8, 10], 2))
print(binary_search([2, 4, 6, 8, 10], 10))
print(binary_search([1, 3, 5, 7], 4))
print(binary_search([5], 5))
print(binary_search([], 5))
