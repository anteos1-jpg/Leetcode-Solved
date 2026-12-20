class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for x in matrix:
            for i in x:
                if target==i:
                    return True
        return False
    
#simple problem, just loop through all rows, if value found, return True