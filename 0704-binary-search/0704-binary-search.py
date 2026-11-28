class Solution:
    def search(self, nums: list[int], target: int) -> int:
        if (nums[0] == target):
            return 0
        left = 0 
        right = len(nums)-1
        while left <= right:
            mid = (left+right)//2
            if(nums[mid]==target):
                return mid 
            elif(target>nums[mid]):
                left = mid+1
            else:
                right = mid-1
        return -1