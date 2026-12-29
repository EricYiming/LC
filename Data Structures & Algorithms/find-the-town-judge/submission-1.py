class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        if n == 1: 
            return 1
        res = [0] * (n + 1)
        h_map = defaultdict(list)
        candidate = []

        for i in range(len(trust)): 
            truster = trust[i][0]
            trusted = trust[i][1]
            h_map[truster].append(trusted)

            res[trusted] += 1
            if res[trusted] == n - 1: 
                candidate.append(trusted)
        for cand in candidate: 
            if len(h_map[cand]) == 0: 
                return cand
        return -1
