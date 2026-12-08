class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        
        prefix = 0

        for i, value in enumerate(nums):
            prefix += value
            if prefix > k:
                return nums
            if prefix < k:
                continue
            if i == n - 1:
                return []

            if nums[i + 1] != value:
                nums[i], nums[i + 1] = nums[i + 1], nums[i]
                return nums

            for j in range(i + 2, n):
                if nums[j] != value:
                    nums[i], nums[j] = nums[j], nums[i]
                    return nums

            for j in range(i):
                if nums[j] != value:
                    nums[j], nums[i + 1] = nums[i + 1], nums[j]
                    return nums

            return []

        return nums