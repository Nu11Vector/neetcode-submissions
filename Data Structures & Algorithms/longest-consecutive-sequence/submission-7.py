class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_count=1
        sorted_nums=sorted(nums)
        for i in range(len(nums)-1):
            count =1
            temp= sorted_nums[i]
            if  sorted_nums[i]-1 not in nums:
                for j in range(i+1,len(nums)):
                        if sorted_nums[j]==temp+1:
                                count=count+1
                                temp=sorted_nums[j]
                if count > max_count:
                    max_count=count
        return max_count
           

            

                

        

          