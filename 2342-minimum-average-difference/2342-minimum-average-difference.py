class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        
        pref = [0] * n
        pref[0] = nums[0]
        for i in range(1, n):
            pref[i] = pref[i - 1] + nums[i]

        mini_avg = 10 ** 9
        ans_idx = -1

        for i in range(n):
            if i == n - 1:
                left = pref[n - 1] // n
                if left < mini_avg:
                    mini_avg = left
                    ans_idx = i
                continue

            left = pref[i] // (i + 1)
            right = (pref[n - 1] - pref[i]) // (n - 1 - i)
            if abs(left - right) < mini_avg:
                mini_avg = abs(left - right)
                ans_idx = i

        return ans_idx