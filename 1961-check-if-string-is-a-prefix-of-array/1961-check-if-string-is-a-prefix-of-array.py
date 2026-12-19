class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n, m = len(s), len(words)

        res = ""
        for i in range(m):
            res += words[i]
            if res == s:
                return True

        return False 
        