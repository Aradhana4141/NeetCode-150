#optimal code
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        group = {}
        for word in strs:
            freq = [0] * 26
            for ch in word:
                freq[ord(ch) - ord('a')] += 1
            key = tuple(freq)
            if key not in group:
                group[key] = []
            group[key].append(word)

        for key in group:
            ans.append(group[key])
        return ans