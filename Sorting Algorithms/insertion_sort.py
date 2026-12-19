'''Here I am writitng a function to sort the array using the insertion sort technique'''

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr

#Tests
print(insertion_sort([7, 3, 5, 2, 9, 1]))
print(insertion_sort([5, 4, 3, 2, 1]))
print(insertion_sort([1, 2, 3, 4, 5]))
print(insertion_sort([-4, 7, -2, 0, 3]))
print(insertion_sort([]))