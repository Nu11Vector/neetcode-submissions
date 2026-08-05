class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}

        for i in range(len(strs)):
            if "".join(sorted(strs[i])) in dic:
                dic["".join(sorted(strs[i]))].append(strs[i])
            else:
                dic["".join(sorted(strs[i]))] = [strs[i]]

        return list(dic.values())
