class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums.sort()
        print(nums)
        # newSet = set(nums)
        return nums[-k]

#sort, return the -k value