class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0 
        max_count=1
        sorted_nums=sorted(set(nums))
        for i in range(len(sorted_nums)-1):
            count =1
            temp= sorted_nums[i]
            for j in range(i+1,len(sorted_nums)):
                    if sorted_nums[j] == temp + 1:
                        count += 1
                        temp = sorted_nums[j]
                    else:
                        break
            if count > max_count:
                max_count=count
        return max_count
           

            

                

        

          