class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dic_set=set(nums)
        highest=0
        for num in dic_set:
            counter=1
            current=num
            if num-1 not in  dic_set:
                while current+1 in dic_set:
                    current=current+1
                    counter=counter+1
            if counter > highest:
                    highest=counter
        return highest
