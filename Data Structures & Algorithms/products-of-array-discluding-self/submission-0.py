#brute force: TC: O(n^2)
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
       
        n=len(nums)
        ans=[]
        for i in range(n):
            j=0
            product=1
            while j<n:
                if j!=i:
                    product*=nums[j]
                j+=1

            ans.append(product)
            
        return ans
        