class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for arr in strs:
            res=res+str(len(arr))+"#"+arr
        return res

    def decode(self, s: str) -> List[str]:
        result=[]
        i=0
        while i < len(s):
            length=""
            while s[i]!="#":
                length=length+s[i]
                i=i+1
            length=int(length)
            i=i+1
            word=s[i:i+length]
            result.append(word)
            i=i+length
        return result 


        

