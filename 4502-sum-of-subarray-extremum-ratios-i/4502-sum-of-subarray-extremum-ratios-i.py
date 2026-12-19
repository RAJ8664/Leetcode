class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        n = len(nums)
        res = 0

        for i in range(n):
            mx, mn = -10 ** 9, 10 ** 9
            for j in range(i, n):
                mx = max(mx, nums[j])
                mn = min(mn, nums[j])
                res += mx / mn

        return res


        