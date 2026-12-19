class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        n = len(nums)
        mp = defaultdict(int)

        for ele in nums:
            if ele in mp:
                mp[ele] += 1
            else:
                mp[ele] = 1

        res = 0
        for key, val in mp.items():
            res += val - 1

        return res