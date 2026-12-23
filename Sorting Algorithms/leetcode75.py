def sortColors(self, nums: list[int]) -> None:
    def partition(nums):
        pivot_idx=len(nums)-1
        i=-1
        j=0
        while j<pivot_idx:
            if nums[j]<=nums[pivot_idx]:
                i+=1
                nums[j], nums[i] = nums[i], nums[j]
            j+=1
        nums[i+1], nums[pivot_idx]=nums[pivot_idx], nums[i+1]
        return i+1
    if len(nums)<=1:
        return nums
    pivot_idx=partition(nums)
    pivot=nums[pivot_idx]
    left=nums[:pivot_idx]
    right=nums[pivot_idx+1:]
    left_sorted=sortColors(left)
    right_sorted=sortColors(right)
    return left_sorted + [pivot] + right_sorted