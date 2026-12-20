class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        n = len(nums)

        res = 0
        same = 0

        for i in range(n):
            if i == 0:
                same = 1
            else:
                if nums[i] == nums[i - 1]:
                    same += 1
                else:
                    res += (same * (same + 1)) // 2
                    same = 1

        if same > 0:
            res += (same * (same + 1)) // 2
        
        return res
            