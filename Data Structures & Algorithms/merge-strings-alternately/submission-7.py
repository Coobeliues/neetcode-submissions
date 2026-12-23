class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n = min(len(word1), len(word2))
        l = 0
        res = ''
        while l < n:
            res += word1[l] + word2[l]
            l += 1
        
        if l < len(word1):
            res += word1[l:]
        if l < len(word2):
            res += word2[l:]
        
        return res