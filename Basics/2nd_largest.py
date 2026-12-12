'''Here I am writing a function that takes a list as input and returns the second largest distinct element of the list'''

def dis(list1):
    set1=set(list1)
    sorted_set1=sorted(set1, reverse=True)
    if len(sorted_set1)<2:
        return None
    return sorted_set1[1]

 
def dis2(list1):                         #The Optimized Version
    largest=None
    second=None
    for num in list1:
        if largest is None or num>largest:
            if largest is not None:
                second=largest
            largest=num
        elif num!=largest and (second is None or num>second):
            second=num
    return second
list1=[10, 10, 9]
list2=[-5, -10, -3, -3]
list3=[7, 7, 7]
list4=[-100, -200]
list5=[0, -1, -2]
list6=[]
print(dis2(list1))
print(dis2(list2))
print(dis2(list3))
print(dis2(list4))
print(dis2(list5))
print(dis2(list6))
