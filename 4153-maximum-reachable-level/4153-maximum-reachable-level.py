class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while t > 0:
            if t < fastRate and t < slowRate:
                break
            if x < 70:
                if t < fastRate:
                    break
                else:
                    t -= fastRate
                x += 1
            else:
                if t < slowRate:
                    break
                else:
                    t -= slowRate
                x += 1

        return min(x, 100)
        