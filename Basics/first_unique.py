'''Here I am writing a function to find the first unique element appearing in the array'''

def first_unique(arr):
    freq=dict()
    for num in arr:
        if num in freq:
            freq[num]+=1
        else:
            freq[num]=1
    for k in freq:
        if freq[k]==1:
            return k
    return None
#Tests
print(first_unique([4,5,1,2,0,4,1,2]))
print(first_unique([1,1,2,2,3]))
print(first_unique([7,7,7]))
print(first_unique([1,2,3,4]))
print(first_unique([]))