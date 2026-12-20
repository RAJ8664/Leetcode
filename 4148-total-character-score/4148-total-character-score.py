class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        n = len(word)
        mp = defaultdict(int)

        for ch in word:
            if ord(ch) - ord('a') in mp:
                mp[ord(ch) - ord('a')] += 1
            else:
                mp[ord(ch) - ord('a')] = 1

        res = 0
        for i in range(len(chars)):
            if mp[ord(chars[i]) - ord('a')] > limits[i]:
                res += limits[i]
            else:
                res += mp[ord(chars[i]) - ord('a')]
        
        return res
        