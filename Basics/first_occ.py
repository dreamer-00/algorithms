'''Here I am writing the function to get the first occurence of the element in the array using binary search'''

def first_occurrence(arr, target):
    left=0
    right=len(arr)-1
    answer=-1
    while left<=right:
        mid=(left+right)//2
        if arr[mid]==target:
            answer=mid
            right=mid-1
        elif arr[mid]<target:
            left=mid+1
        else:
            right=mid-1
    return answer

#Tests
print(first_occurrence([1,2,2,2,2,3,4,5], 2))
print(first_occurrence([1,2,3,4,5], 3))
print(first_occurrence([2,2,2,2], 2))
print(first_occurrence([1,3,5,7], 4))
print(first_occurrence([], 5))

'''Here is the function for the last occurence of an element'''

def last_occur(arr, target):
    left=0
    right=len(arr)-1
    answer=-1
    while left<=right:
        mid=(left+right)//2
        if arr[mid]==target:
            answer=mid
            left=mid+1
        elif arr[mid]<target:
            left=mid+1
        else:
            right=mid-1
    return answer

#Tests
print(last_occur([1,2,2,2,2,3,4,5], 2))
print(last_occur([1,2,3,4,5], 3))
print(last_occur([2,2,2,2], 2))
print(last_occur([1,3,5,7], 4))
print(last_occur([], 5))

def count_occ(arr, target):
    first=first_occurrence(arr, target)
    last=last_occur(arr, target)
    if first==-1 and last==-1:
        return 0
    else:
        return last-first+1

#Tests
print(count_occ([1,2,2,2,2,3,4,5], 2))
print(count_occ([1,2,3,4,5], 3))
print(count_occ([2,2,2,2], 2))
print(count_occ([1,3,5,7], 4))
print(count_occ([], 5))