class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_strs = {}

        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))

            if key not in dict_strs:
                dict_strs[key] = []
            dict_strs[key].append(strs[i])

        return list(dict_strs.values())