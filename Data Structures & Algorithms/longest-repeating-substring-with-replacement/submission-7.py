class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        chars = set()
        res = 0
        for c in s:
            chars.add(c)
        for c in chars:
            #print(f'char: {c}')
            l = 0
            r = 0
            rep = k
            while r < len(s):
                
                if s[r] != c:
                    if rep > 0:
                        rep -= 1
                    else:
                        while l < r and s[l] == c:
                            l += 1
                        l += 1    
                res = max(res, r - l + 1)
                #print(f'l: {l}, r: {r}, rep: {rep}, res: {res}')
                r += 1
        return res