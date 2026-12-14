''' Here I am writing a function which is the solution of the famous Two-Sum Problem'''

def twosum(list1, target):                      #The o(n^2) version
    for i in range(0, len(list1)):
        for j in range(i+1, len(list1)):
            if list1[i]+list1[j]==target:
                return (i, j)
    return None
list1=[2,7,11,15]
result=twosum(list1, 22)
print(result)

def twosum_opt(list1, target):                  #The Optimized Version o(n)
    seen=dict()
    for i, num in enumerate(list1):
        complement=target-num
        if complement in seen:
            return (seen[complement], i)
        seen[num]=i
    return None
print(twosum_opt([2, 7, 11, 15], 9))
print(twosum_opt([2, 1, 9, 7], 9))
print(twosum_opt([3, 3], 6))
print(twosum_opt([1, 2, 3], 10))
print(twosum_opt([3, 2, 4], 6))
    

        

