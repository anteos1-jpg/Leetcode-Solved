class Solution:
    def findMin(self, nums: List[int]) -> int:
        # return min(nums)
        minNum = nums[0]
        for x in nums:
            if x<minNum:
                minNum = x
        return minNum
    
#set minimum number to first index so we have something to compare it to
#itr through next values, compare previous to current
#if current is lower than prev, set min to current
#return value