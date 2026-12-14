'''Here I am writing a function to build the prefix array difference'''

def prefix_diff(list1):
    diff=[0]*(len(list1)+1)
    diff[0]=list1[0]
    if len(list1)==0:
        return diff
    for i in range(1, len(list1)):
        diff[i]=list1[i]-list1[i-1]
    return diff
# prefix1=prefix_diff([2, 4, 1, 5, 3])
# print(prefix1)

def range_update(diff, left, right, value):
    diff[left]+=value
    diff[right+1]-=value
    return diff
def reconstruct(updated_diff):
    result=[]
    sum=0
    for i in range(0, len(updated_diff)-1):
        sum+=updated_diff[i]
        result.append(sum)
    return result

# print(range_update(prefix1, 1, 3, 3))

'''
Operation Complexity
    Build difference array	    O(n)
    One range update	        O(1)
    q range updates	            O(q)
    Reconstruct array	        O(n)
    Total                       O(n+q)
'''

#Test1
# arr = [1, 2, 3, 4, 5, 6]
# print("The prefix difference array is:", prefix_diff(arr))
# print("After updating range")
# arr1=range_update(prefix_diff(arr), 1, 4, 3)
# arr2=range_update(arr1, 0, 2, 2)
# arr3=range_update(arr2, 3, 5, 4)
# result=reconstruct(arr3)
# print(result)

#Test2
arr = [5, 8, 2, 10, 4, 6, 3]
print("The prefix difference array is:", prefix_diff(arr))
print("After updating range")
arr1=range_update(prefix_diff(arr), 0, 3, 5)
arr2=range_update(arr1, 2, 5, -2)
arr3=range_update(arr2, 1, 6, 4)
arr4=range_update(arr3, 3, 4, 10)
result=reconstruct(arr4)
print(result)
