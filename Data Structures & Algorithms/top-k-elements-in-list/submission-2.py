from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict={}
        for n in nums:
            if n in dict:
                dict[n]+=1
            else:
                dict[n]=1
        sorted_dict= sorted(dict.items(),key=lambda x:x[1],reverse=True)
        result=[]
        for i in range(k):
            result.append(sorted_dict[i][0])
        return result



        

        
            


        
        