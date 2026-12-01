class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ''

        s = strs[0]

        for i in range(1, len(strs)):
            while s != strs[i][:len(s)]:
                s = s[: -1]
        
        return s