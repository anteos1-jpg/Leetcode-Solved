class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countOne = {}
        countTwo = {}
        for x in s:
            if x not in countOne:
                countOne[x] = 0
            countOne[x]+=1
        for y in t:
            if y not in countTwo:
                countTwo[y] = 0
            countTwo[y]+=1
        return countOne == countTwo