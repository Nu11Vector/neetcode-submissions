class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        arr=list(s)
        max_count=0
        count=0
        tracker=0
        for k in range(len(arr)):
            while arr[k]in arr[tracker:k]:
                tracker+=1
            max_count = max(max_count, k - tracker + 1)

        return max_count

            
            
        
