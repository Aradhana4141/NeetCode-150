# brute force -> # sorting
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        longest=1
        for i in range(len(nums)):
            if nums[i]==nums[i-1]+1:
                longest+=1
        return longest

        