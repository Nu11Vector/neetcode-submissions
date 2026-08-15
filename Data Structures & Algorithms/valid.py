class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_lower=s.lower()
        i=0
        j=len(s_lower)-1
        while i<j:
            if s_lower[i]==s_lower[j]:
                i=i+1
                j=j-1
            elif not  s_lower[i].isalnum():
                    i=i+1
            elif not  s_lower[j].isalnum():
                    j=j-1
            else:
                return False
        return True
