class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        res = []

        start1, start2, count = 0, n, 0

        while count < n:
            res.append(nums[start1])
            res.append(nums[start2])
            
            count += 1
            start1 += 1
            start2 += 1

        return res 