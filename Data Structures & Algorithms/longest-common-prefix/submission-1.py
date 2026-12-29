class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""
        idx = 0
        while idx < len(strs[0]): 
            cur = strs[0][idx]
            for i in range(len(strs)): 
                if len(strs[i]) <= idx or strs[i][idx] != cur: 
                    return res
            res+=cur
            idx += 1
        return res

            
        



        