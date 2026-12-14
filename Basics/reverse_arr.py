''' Here I am writing a funciton to reverse an array using two pointers'''
def rev(list1):
    left=0
    right=len(list1)-1
    while left<right:
        something=list1[left]
        list1[left]=list1[right]
        list1[right]=something
        left+=1
        right=right-1
    return list1
print(rev([10, 20, 30, 40, 50]))
print(rev([1, 2, 3, 4]))
print(rev([7]))
print(rev([]))