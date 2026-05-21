class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict={}
        if len(s)!=len(t):
            return False
        distinct=sorted((s))
        distinct1=sorted((t))
        for i in range(len(distinct)):
            if distinct[i]!=distinct1[i]:
                return False
        return True
    

        