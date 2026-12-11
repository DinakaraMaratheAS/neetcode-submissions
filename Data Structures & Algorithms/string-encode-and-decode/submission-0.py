class Solution:

    def encode(self, strs: List[str]) -> str:
        nstr=""
        for i in range(len(strs)):
            n=len(strs[i])
            nstr+= str(n)+"#"+strs[i]
        return nstr
    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j=i
            while s[j]!="#":
                j+=1
            n=int(s[i:j])
            word=s[j+1:j+1+n]
            result.append(word)
            i=j+1+n
        return result