class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        temp=[1]*len(nums)*len(nums)
        for q in nums:
            temp[q]+=nums[q]
        for i in temps:
            for j in temps:
                if j==i:
                 continue
                nums[i]+=temps[j]

        