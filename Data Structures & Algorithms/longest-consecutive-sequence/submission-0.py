class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0
        
        for v in nums_set:
            if (v - 1) not in nums_set:
                length = 0
                while (v + length) in nums_set:
                    length += 1
                longest = max(longest, length)
        return longest
