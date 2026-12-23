class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isAlph(i):
            if 'a' <= s[i] <= 'z' or '0' <= s[i] <= '9' or 'A' <= s[i] <= 'Z':
               return True
            
            return False
        
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not isAlph(l):
                l += 1
            while l < r and not isAlph(r):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
            
        
        return True