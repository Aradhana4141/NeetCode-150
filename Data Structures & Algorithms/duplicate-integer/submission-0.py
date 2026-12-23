#hashmap used (set can also be used)
#TC: O(n) , SC:O(n)
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mp={}
        for i in nums:
            mp[i]=mp.get(i,0)+1
        
        for k,v in mp.items():
            if v>1:
                return True
        return False
        