#brute force
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        ans=[]
        pairs=[]
        for i in nums:
            freq[i]=freq.get(i,0)+1

        for key, val in freq.items():
            pairs.append((val,key))
        pairs.sort(reverse=True)

        for i in range(k):
            ans.append(pairs[i][1])
        return ans