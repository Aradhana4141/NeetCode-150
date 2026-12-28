#brute force
class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded=""

        encoded=','.join(strs)
        return encoded

    def decode(self, s: str) -> List[str]:
        if s=="":
            return [""]

        return s.split(",")