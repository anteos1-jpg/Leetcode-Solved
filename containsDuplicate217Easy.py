class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        num_set = set()
        for num in nums:#each number in the list
            if num in num_set:#if the number is in the set
                return True#return true then stop
            num_set.add(num)
            
#multiple different ways to go about the problem
#can do a simple set, easiest, making both time and space complexity O(n)
#can also do a hashmap storing counts then checking the count of each val being 2+, stopping at the first value that makes it true
#can also sort them and check if the next value/s are also that number, if true, return true