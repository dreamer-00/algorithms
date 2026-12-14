'''Here I am writing a function to build a prefix sums array'''

def prefix_sums(list1):
    sum=0
    for i in range(0, len(list1)):
        sum+=list1[i]
        list1[i]=sum
    return list1
prefix1=prefix_sums([1,2,3,4,5,6,7,8,9,10])
print(prefix1)

'''Here I am writing a function to get sum of specific range of elements on respective indexes'''

def prefix_range(prefix, left, right):
    if left==0:
        return prefix[right]
    else:
        return prefix[right]-prefix[left-1]

        
print(prefix_range(prefix1, 2, 5))



        
