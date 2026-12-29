class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        def valid(a): 
            l, r = 0, len(a) - 1
            while l < r: 
                if a[l] != a[r]: 
                    return False
                l += 1
                r -= 1
            return True
            

        l, r = 0, len(s) - 1
        while l < r: 

            if s[l] != s[r]: 
                return valid(s[l: r]) or valid(s[l + 1: r + 1])

            l += 1
            r -= 1

        return True