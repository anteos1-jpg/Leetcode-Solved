class Solution:
    def isPalindrome(self, s: str) -> bool:
        #convert all uppercase letters to lowercase
            #use .lower()
        #remove all non letter and numbers
        #return if all the same front and back
        s = s.replace(" ", "")
        b = s.lower()
        filtered_s = ''.join(char for char in b if char.isalnum())
        #remove punct
        revFilt = filtered_s[::-1]
        #reverse
        return filtered_s == revFilt
