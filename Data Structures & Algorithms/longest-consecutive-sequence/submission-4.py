#optimal : hashset : removes duplicates and it is unordered
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set=set(nums)
        longest=0

        if not nums:
            return 0

        for num in num_set:
            #find beginning of consecutive sequence -> this is logic 
            if not num-1 in num_set:
                curr=num
                count=1
                #next consecutive num 
                while curr+1 in num_set:
                    curr+=1
                    count+=1
                longest=max(count,longest)
            return longest



        