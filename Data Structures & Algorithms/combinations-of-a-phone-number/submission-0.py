class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "":
            return []
        d2c = {"2": ["a", "b", "c"], "3": ["d", "e", "f"], "4": ["g", "h", "i"], "5": ["j", "k", "l"], "6": ["m", "n", "o"], "7": ["p", "q", "r", "s"], "8": ["t", "u", "v"], "9": ["w", "x", "y", "z"] }
        res = []


        def dfs(d, cur):
            nonlocal d2c
            nonlocal res
            if len(d) == 1:
                for c in d2c[d]:
                    res.append(cur + c)
                return
            else:
                for c in d2c[d[0]]:
                    dfs(d[1:], cur + c)

        dfs(digits, "")

        return res