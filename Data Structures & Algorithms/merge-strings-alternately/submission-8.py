class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n = min(len(word1), len(word2))
        l = 0
        res = []
        while l < n:
            res.append(word1[l])
            res.append(word2[l])
            l += 1
        
        return ''.join(res) + word1[l:] + word2[l:]
        