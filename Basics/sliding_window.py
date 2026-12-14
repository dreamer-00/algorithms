'''Here I am writing the function for the sliding window technique'''

def max_window_sum(arr, k):
    curr_sum=sum(arr[:k])
    max_sum=curr_sum
    for i in range(k, len(arr)):
        curr_sum=curr_sum-arr[i-k]+arr[i]
        max_sum=max(max_sum, curr_sum)
    return max_sum

#Test1
print(max_window_sum([3, 5, 2, 8, 4, 7], 3))
print(max_window_sum([2, 4, 1, 5, 3, 8, 2], 3))
print(max_window_sum([1, 3, 2, 6, 4, 8, 2, 5], 3))

def min_window_sum(arr, k):
    curr_sum=sum(arr[:k])
    min_sum=curr_sum
    for i in range(k, len(arr)):
        curr_sum=curr_sum-arr[i-k]+arr[i]
        min_sum=min(min_sum, curr_sum)
    return min_sum

print(min_window_sum([1, 3, 2, 6, 4, 8, 2, 5], 3))

def min_subarr_length(arr, target):
    left=0
    curr_sum=0
    min_len=float('inf')
    for right, val in enumerate(arr):
        curr_sum+=val
        while curr_sum>=target:
            min_len=min(min_len, right-left+1)
            curr_sum-=arr[left]
            left+=1
    return 0 if min_len==float('inf') else int(min_len)

#Tests
print(min_subarr_length([2, 3, 1, 2, 4, 3], 7))
print(min_subarr_length([1, 2, 3, 4, 5], 11))
print(min_subarr_length([1, 1, 1, 1], 5))
print(min_subarr_length([5, 1, 3, 5, 10, 7, 4, 9, 2, 8], 15))
