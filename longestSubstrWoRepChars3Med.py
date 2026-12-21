class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #define a set
        #make a left and right pointer
        charSet = set()
        left = 0
        maxVal = 0

        for rightVal in range(len(s)):
        #right pointer
            while s[rightVal] in charSet:
            #itr through indexes from right
                charSet.remove(s[left])
                #move left over by 1 to the right
                left+=1
                #then remove that left char from the window
            charSet.add(s[rightVal])
            if len(charSet)>maxVal:
                maxVal = len(charSet)
            #maxVal = max(maxVal, rightVal-left+1)
        return maxVal

#I made my mistake by incr left before moving over
#and not taking the difference of right-left+1