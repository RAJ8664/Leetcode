class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)

        updated = [0] * n 
        for i in range(k):
            for j in range(n):
                updated[j] = nums[j]
                
            for j in range(n):
                if j > 0 and nums[j] > nums[j - 1]:
                    updated[j] += 1
                if j < n - 1 and nums[j] <= nums[j + 1]:
                    updated[j] -= 1

            for j in range(n):
                nums[j] = updated[j] 

        return nums
        