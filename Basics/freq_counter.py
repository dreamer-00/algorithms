''' Here I have written a function which takes a list as input and counts the frequency of each element and returns a dictionary mapping it'''
def freq_counter(list1):
    freq1=dict()
    for num in list1:
        if num in freq1.keys():
            freq1[num]+=1
        else:
            freq1[num]=1
    freq1=dict(sorted(freq1.items()))
    return freq1
lst1=[1,2,2,3,4,2,1,1,1,12,3,4,4,2,1,2,5,7,4,2,1,1,3,6,7,5,4,3,2,2,4,5,5]
result=freq_counter(lst1)
print(result)