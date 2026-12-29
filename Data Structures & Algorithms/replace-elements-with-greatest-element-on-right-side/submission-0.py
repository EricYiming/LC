class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        highest = -1
        res = [-1] * n
        for i in range(n - 2, -1, -1): 
            highest = max(arr[i + 1], highest)
            res[i] = highest

        return res


        