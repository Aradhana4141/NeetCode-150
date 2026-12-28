#better solution
class Solution:

#Encoding: converting list of strings into one single str
    def encode(self, strs: List[str]) -> str:
        encoded=""

        for word in strs:
            encoded+=str(len(word))+"#"+word
        return encoded


#Decoding: converting one single str into list 
    def decode(self, s: str) -> List[str]:
        decoded=[]
        i=0

        while i<len(s):
            j=i

            while s[j]!="#":
                j+=1
            
            length=int(s[i:j])
            start=j+1
            end=start+length

            word=s[start:end]
            decoded.append(word)
            i=end
        return decoded
