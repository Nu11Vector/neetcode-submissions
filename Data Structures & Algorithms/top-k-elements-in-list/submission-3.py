from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic={}
        ans=[]
        for i in range(len(nums)):
            if nums[i] not in dic:
                dic[nums[i]]=1
            else:
                dic[nums[i]]+=1
        sorted_dict=(sorted(dic.items(),key=lambda x:x[1],reverse=True))
        for i in range (0,k):
            ans.append(sorted_dict[i][0])
        return ans

        


        

        
            


        
        