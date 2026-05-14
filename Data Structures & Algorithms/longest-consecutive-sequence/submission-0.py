class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        asc=sorted(nums)
        count=1
        longest=1
        for i in range(1,len(asc)):
            if asc[i] == asc[i - 1] + 1:
                count += 1
            elif asc[i] == asc[i - 1]:
                 continue   # skip duplicates
            else:
                      count = 1
            longest = max(longest,count)
        return longest


          