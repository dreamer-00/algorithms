def height_checker(heights):
    org_heights=heights.copy()
    n=len(heights)
    count=0
    for i in range(n-1):
        min_idx=i
        for j in range(i+1, n):
            if heights[j]<heights[min_idx]:
                min_idx=j
        heights[i], heights[min_idx]=heights[min_idx], heights[i]
    for i in range(n):
        if heights[i]!=org_heights[i]:
            count+=1
    return count
print(height_checker([1, 1, 4, 2, 1, 3]))

def height_checker2(arr):
    org_arr=arr.copy()
    for i in range(1, len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    count=0
    for i in range(len(arr)):
        if arr[i]!=org_arr[i]:
            count+=1
    return count
print(height_checker2([1,1,4,2,1,3]))