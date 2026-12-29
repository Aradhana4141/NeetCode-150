#optimal : O(n)
# pattern prefix : everything before curr is i  -> use i-1
#suffix: everything before curr -> use i+1
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n=len(nums)
        prefix=[1]*n
        suffix=[1]*n 
        ans=[]       
        
        # prefix : left to right (first half )
        for i in range(1,n):
            prefix[i]=nums[i-1]*prefix[i-1]
        
        #suffix: right to left (second half)
        for i in range(n-2,-1,-1):
            suffix[i]=nums[i+1]*suffix[i+1]
        
        #ans=prefix*suffix
        for i in range(n):
            ans.append(prefix[i]*suffix[i])
        return ans