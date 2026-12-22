class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0
        for num in seen:
            length = 0
            if (num - 1) not in seen:
                while (num + length) in seen:
                    length += 1
            
            longest = max(length, longest)

        return longest