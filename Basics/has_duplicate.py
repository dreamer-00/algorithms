'''Here I wrote a function that check if the array has a duplicate element'''


def has_duplicate(arr):
    if len(set(arr))!= len(arr):
        return True
    else:
        return False

#Tests
print(has_duplicate([1,2,2,3,4,5]))
print(has_duplicate([1,2,3,4]))